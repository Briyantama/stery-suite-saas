"""One-shot, idempotent migration: docs/tracking/tracker.json -> GitHub issues (Epic > Story > Task).

Epic  = stage S0..S5                 label type:epic,  issue type Feature
Story = stage x product (S2-POS)     label type:story, issue type Feature
Task  = tracker task (S2.11)         label type:task,  issue type Task
Hierarchy = native sub-issues (GitHub shows progress bars). Completed -> closed. Changelog -> task comments.
Re-run safe: issues are matched by title and skipped if they exist.

  python scripts/tracker_to_issues.py --dry-run
  python scripts/tracker_to_issues.py --project N    # N = user project number (token needs `project` scope)
"""
import json, os, subprocess, sys, time
from collections import defaultdict
from pathlib import Path

REPO, OWNER = "Briyantama/stery-suite-saas", "Briyantama"
TRACKER = Path(__file__).resolve().parent.parent / "docs" / "tracking" / "tracker.json"
PRODUCT = {"SEL": "SELA", "POS": "POS-Stery", "HRS": "HRIS-Stery", "KIT": "stery-kit", "SUI": "Suite platform"}
STATUS_LABEL = {"In Progress": "status:in-progress", "Pending Verification": "status:pending-verification"}
COLORS = {"type:epic": "5319e7", "type:story": "1d76db", "type:task": "0e8a16",
          "status:in-progress": "fbca04", "status:pending-verification": "d93f0b"}
ENV = os.environ


def build_plan(data):
    """Pure: tracker.json -> (epics, stories, tasks)."""
    epics = [{"key": m["id"], "title": f"[{m['id']}] {m['name'].split(': ', 1)[-1]}", "type": "Feature",
              "labels": ["type:epic", f"stage:{m['id']}"], "body": f"Stage {m['name']}. Stories are sub-issues."}
             for m in data["milestones"]]
    pairs = sorted({(t["milestone"], t["product"]) for t in data["tasks"]})
    stories = [{"key": f"{m}-{p}", "parent": m, "title": f"[{m}-{p}] {PRODUCT[p]}: {m}", "type": "Feature",
                "labels": ["type:story", f"stage:{m}", f"product:{p}"], "body": f"{PRODUCT[p]} work for stage {m}. Tasks are sub-issues."}
               for m, p in pairs]
    tasks = []
    for t in data["tasks"]:
        facts = [("Product", PRODUCT[t["product"]]), ("FRs", t["frs"]), ("RED", t["red"]), ("GREEN", t["green"]),
                 ("Coverage", t["coverage"]), ("Deliverables", t["deliverables"]), ("Tracker status", t["status"]),
                 ("Last updated", t["updated"])]
        tasks.append({"key": t["id"], "parent": f"{t['milestone']}-{t['product']}", "title": f"[{t['id']}] {t['task']}",
                      "type": "Task", "closed": t["status"] == "Completed",
                      "labels": ["type:task", f"stage:{t['milestone']}", f"product:{t['product']}"]
                      + ([STATUS_LABEL[t["status"]]] if t["status"] in STATUS_LABEL else []),
                      "body": t["description"] + "\n\n" + "\n".join(f"- **{k}:** {v}" for k, v in facts if v)})
    return epics, stories, tasks


TRANSIENT = ("timeout", "TLS handshake", "connection reset", "EOF", "HTTP 502", "HTTP 503", "HTTP 504")


def gh(*args):
    for attempt in range(4):  # retry transient network errors; GitHub-side 4xx fail fast
        r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", env=ENV)
        if not r.returncode or not any(t in r.stderr for t in TRANSIENT):
            break
        time.sleep(5 * (attempt + 1))
    if r.returncode:
        sys.exit(f"gh {' '.join(args[:3])} failed: {r.stderr.strip()}")
    return r.stdout


def write(*args):
    out = gh(*args)
    time.sleep(1)  # GitHub secondary rate limit on content creation
    return out


def main(argv):
    global ENV
    data = json.loads(TRACKER.read_text(encoding="utf-8"))
    epics, stories, tasks = build_plan(data)
    print(f"{len(epics)} epics, {len(stories)} stories, {len(tasks)} tasks ({sum(t['closed'] for t in tasks)} closed)")
    if "--dry-run" in argv:
        return
    project = argv[argv.index("--project") + 1] if "--project" in argv else None
    ENV = {**os.environ, "GH_TOKEN": gh("auth", "token", "-u", OWNER).strip()}  # owner account: has push

    have = {l["name"] for l in json.loads(gh("label", "list", "-R", REPO, "--limit", "300", "--json", "name"))}
    for name in sorted({l for x in epics + stories + tasks for l in x["labels"]} - have):
        write("label", "create", name, "-R", REPO, "--color", COLORS.get(name, "c5def5"))

    existing = {}
    for line in gh("api", "--paginate", f"repos/{REPO}/issues?state=all&per_page=100",
                   "--jq", ".[] | select(.pull_request | not) | {id, number, title}").splitlines():
        i = json.loads(line)
        existing[i["title"]] = i
    made, fresh = {}, set()
    for x in epics + stories + tasks:
        i = existing.get(x["title"])
        if not i:
            args = ["api", f"repos/{REPO}/issues", "-f", f"title={x['title']}", "-f", f"body={x['body']}", "-f", f"type={x['type']}"]
            for l in x["labels"]:
                args += ["-f", f"labels[]={l}"]
            i = json.loads(write(*args))
            fresh.add(x["key"])
            if "parent" in x:
                write("api", f"repos/{REPO}/issues/{made[x['parent']]['number']}/sub_issues", "-F", f"sub_issue_id={i['id']}")
            if x.get("closed"):
                write("api", "-X", "PATCH", f"repos/{REPO}/issues/{i['number']}", "-f", "state=closed", "-f", "state_reason=completed")
            print(f"#{i['number']} {x['title']}")
        if project:  # item-add is idempotent
            write("project", "item-add", project, "--owner", OWNER, "--url", f"https://github.com/{REPO}/issues/{i['number']}")
        made[x["key"]] = i

    for c in data["changelog"]:  # only on issues created in this run, so re-runs never duplicate
        if c["task"] in fresh:
            write("api", f"repos/{REPO}/issues/{made[c['task']]['number']}/comments", "-f",
                  f"body=**Change log {c['date']}** ({c['module']})\n\n{c['summary']}\n\n- Breaking: {c['breaking']}\n"
                  f"- Decisions: {c['decisions']}\n- Commits: {c['commits']}")


if __name__ == "__main__":
    main(sys.argv[1:])
