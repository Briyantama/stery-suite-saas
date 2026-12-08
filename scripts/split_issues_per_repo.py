"""Split the suite issues per product repo (idempotent, re-run safe). Run after tracker_to_issues.py.

Suite repo keeps stage epics S0..S5 + SUI work. Per product repo (POS, HRS, KIT, SEL):
  Epic  = the transferred suite story [S2-POS] -> "[S2] ..."  (stays a sub-issue of the suite epic: cross-repo rollup)
  Story = FSD module of the task's first FR id "[S2-POS-04] SAL ..."
  Task  = transferred suite task, re-parented under its module story
SELA additionally gets its own backlog (SELA/docs/tracking/tracker.json): Epic Mx > Story Mx-area > Task Tn.n.

  python scripts/split_issues_per_repo.py --dry-run
  python scripts/split_issues_per_repo.py [--project 1]
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

import tracker_to_issues as base
from tracker_to_issues import OWNER, PRODUCT, STATUS_LABEL, gh, write

ROOT = Path(__file__).resolve().parent.parent
REPOS = {"POS": "POS-Stery", "HRS": "HRIS-Stery", "KIT": "stery-kit", "SEL": "SELA"}
FSD = {"SUI": ROOT / "docs/FSD_Stery_Suite.en.md", "POS": ROOT / "POS-Stery/docs/FSD_POS.en.md",
       "HRS": ROOT / "HRIS-Stery/docs/FSD_HRIS.en.md"}
SELA_TRACKER = ROOT / "SELA/docs/tracking/tracker.json"


def fsd_modules(path):
    """FSD '### 4.04 SAL (sale, discount, receipt): ...' -> {'04': 'SAL (sale, discount, receipt)'}."""
    out = {}
    for m in re.finditer(r"^### 4\.(\w+)[ :]+(.+)$", path.read_text(encoding="utf-8"), re.M):
        out[m.group(1)] = re.sub(r":?\s*(Not started|Deferred|\(Deferred\))\s*$", "", m.group(2)).strip()
    return out


def module_key(task, mods):
    """First FR id of a task -> (module code, title). No FR -> ('00', 'General')."""
    m = re.search(r"FR-(\w+?)-(\w+)\.\d+", task["frs"])
    if not m:
        return "00", "General"
    return m.group(2), mods.get(m.group(1), {}).get(m.group(2), m.group(2))


def area_of(module):
    """SELA module path string -> story area. ponytail: first path token decides; mixed tasks land in their first area."""
    first = module.split(",")[0].strip()
    if first.startswith("apps/web"): return "web", "Web app"
    if first.startswith("docs"): return "docs", "Docs"
    if first.startswith(("deploy", "scripts", ".github", "operations", "cross")): return "ops", "Deploy, scripts, ops"
    return "api", "API and services"


def facts_body(t, extra):
    facts = [(k, v) for k, v in extra + [("FRs", t["frs"]), ("RED", t["red"]), ("GREEN", t["green"]), ("Coverage", t["coverage"]),
             ("Deliverables", t["deliverables"]), ("Tracker status", t["status"]), ("Last updated", t["updated"])] if v]
    return t["description"] + "\n\n" + "\n".join(f"- **{k}:** {v}" for k, v in facts)


class Repo:
    def __init__(self, name, project):
        self.name, self.full, self.project = name, f"{OWNER}/{name}", project
        self.labels = {l["name"] for l in json.loads(gh("label", "list", "-R", self.full, "--limit", "300", "--json", "name"))}
        self.issues = {}
        for line in gh("api", "--paginate", f"repos/{self.full}/issues?state=all&per_page=100",
                       "--jq", ".[] | select(.pull_request | not) | {id, number, title}").splitlines():
            i = json.loads(line); self.issues[i["title"]] = i

    def label(self, l):
        if l not in self.labels:
            write("label", "create", l, "-R", self.full, "--color", base.COLORS.get(l, "c5def5")); self.labels.add(l)

    def create(self, title, body, itype, labels, closed=False):
        if title in self.issues:
            return self.issues[title], False
        for l in labels: self.label(l)
        args = ["api", f"repos/{self.full}/issues", "-f", f"title={title}", "-f", f"body={body}", "-f", f"type={itype}"]
        for l in labels: args += ["-f", f"labels[]={l}"]
        i = json.loads(write(*args))
        if closed:
            write("api", "-X", "PATCH", f"repos/{self.full}/issues/{i['number']}", "-f", "state=closed", "-f", "state_reason=completed")
        self.issues[title] = i
        if self.project:
            write("project", "item-add", self.project, "--owner", OWNER, "--url", f"https://github.com/{self.full}/issues/{i['number']}")
        print(f"{self.name}#{i['number']} {title}")
        return i, True

    def link(self, parent, child, itype=None):
        r = base.subprocess.run(["gh", "api", "-X", "POST", f"repos/{self.full}/issues/{parent['number']}/sub_issues",
                                 "-F", f"sub_issue_id={child['id']}", "-F", "replace_parent=true"],
                                capture_output=True, text=True, encoding="utf-8", env=base.ENV)
        if r.returncode and "duplicate sub-issues" not in r.stderr:  # already linked = fine (re-run)
            sys.exit(f"link {parent['number']} <- {child['number']} failed: {r.stderr.strip()}")
        if itype:  # transfer drops the issue type
            write("api", "-X", "PATCH", f"repos/{self.full}/issues/{child['number']}", "-f", f"type={itype}")

    def adopt(self, suite, title, labels):
        """Transfer the suite issue with this title here (or find it if already moved) and (re)apply its labels.
        Labels must exist in the destination BEFORE transfer or GitHub drops them from the issue."""
        for l in labels: self.label(l)
        if title not in self.issues:
            n = suite[title]["number"]
            num = int(write("issue", "transfer", str(n), self.full).strip().rsplit("/", 1)[1])
            i = json.loads(gh("api", f"repos/{self.full}/issues/{num}"))
            self.issues[title] = {"id": i["id"], "number": num, "title": title}
            print(f"moved suite#{n} -> {self.name}#{num}")
        i = self.issues[title]
        args = ["api", f"repos/{self.full}/issues/{i['number']}/labels"]
        for l in labels: args += ["-f", f"labels[]={l}"]
        write(*args)  # POST adds; idempotent
        return i

    def retitle_as_epic(self, i, title):
        self.label("type:epic")
        write("api", "-X", "PATCH", f"repos/{self.full}/issues/{i['number']}", "-f", f"title={title}", "-f", "type=Feature")
        try:
            gh("api", "-X", "DELETE", f"repos/{self.full}/issues/{i['number']}/labels/type:story")
        except SystemExit:
            pass  # label absent: transfer dropped it
        self.issues[title] = i


def split_products(data, suite, project):
    mods = {k: fsd_modules(p) for k, p in FSD.items()}
    ms = {m["id"]: m["name"].split(": ", 1)[-1] for m in data["milestones"]}
    for prod, name in REPOS.items():
        repo = Repo(name, project)
        by_stage = defaultdict(list)
        for t in data["tasks"]:
            if t["product"] == prod: by_stage[t["milestone"]].append(t)
        for stage, ts in sorted(by_stage.items()):
            epic_title = f"[{stage}] {ms[stage]}"
            elabels = ["type:epic", f"stage:{stage}", f"product:{prod}"]
            if epic_title in repo.issues:
                epic = repo.issues[epic_title]
                for l in elabels: repo.label(l)
                write("api", f"repos/{repo.full}/issues/{epic['number']}/labels", *[a for l in elabels for a in ("-f", f"labels[]={l}")])
            else:
                epic = repo.adopt(suite, f"[{stage}-{prod}] {PRODUCT[prod]}: {stage}", elabels)
                repo.retitle_as_epic(epic, epic_title)
            stories = {}
            for t in ts:
                code, mt = module_key(t, mods)
                if code not in stories:
                    stories[code], new = repo.create(f"[{stage}-{prod}-{code}] {mt}"[:80],
                                                     f"{mt}: {ms[stage]} ({PRODUCT[prod]}). Tasks are sub-issues.", "Feature",
                                                     ["type:story", f"stage:{stage}", f"product:{prod}"])
                    if new: repo.link(epic, stories[code])
                tl = ["type:task", f"stage:{stage}", f"product:{prod}"] + ([STATUS_LABEL[t["status"]]] if t["status"] in STATUS_LABEL else [])
                repo.link(stories[code], repo.adopt(suite, f"[{t['id']}] {t['task']}", tl), "Task")


def sela_backlog(project):
    s = json.loads(SELA_TRACKER.read_text(encoding="utf-8"))
    repo = Repo("SELA", project)
    fresh, made, stories = set(), {}, {}
    for m in s["milestones"]:
        made[m["id"]], _ = repo.create(f"[{m['id']}] {m['name'].split(': ', 1)[-1]}", f"{m['name']}. Stories are sub-issues.",
                                       "Feature", ["type:epic", f"stage:{m['id']}"])
    for t in s["tasks"]:
        a, an = area_of(t["module"])
        key = (t["milestone"], a)
        if key not in stories:
            stories[key], new = repo.create(f"[{t['milestone']}-{a}] {an}", f"{an} work for {t['milestone']}. Tasks are sub-issues.",
                                            "Feature", ["type:story", f"stage:{t['milestone']}", f"area:{a}"])
            if new: repo.link(made[t["milestone"]], stories[key])
        i, new = repo.create(f"[{t['id']}] {t['task']}", facts_body(t, [("Module", t["module"])]), "Task",
                             ["type:task", f"stage:{t['milestone']}", f"area:{a}"]
                             + ([STATUS_LABEL[t["status"]]] if t["status"] in STATUS_LABEL else []),
                             closed=t["status"] == "Completed")
        if new:
            repo.link(stories[key], i); fresh.add(t["id"]); made[t["id"]] = i
    for c in s["changelog"]:  # only on tasks created in this run
        if c["task"] in fresh:
            write("api", f"repos/{repo.full}/issues/{made[c['task']]['number']}/comments", "-f",
                  f"body=**Change log {c['date']}** ({c['module']})\n\n{c['summary']}\n\n- Breaking: {c['breaking']}\n"
                  f"- Decisions: {c['decisions']}\n- Commits: {c['commits']}")
    return len(s["tasks"])


def main(argv):
    data = json.loads(base.TRACKER.read_text(encoding="utf-8"))
    mods = {k: fsd_modules(p) for k, p in FSD.items()}
    groups = defaultdict(set)
    for t in data["tasks"]:
        if t["product"] in REPOS: groups[t["product"]].add(module_key(t, mods)[0])
    assert module_key({"frs": ""}, mods) == ("00", "General") and area_of("apps/web (x)")[0] == "web" and area_of("services/media")[0] == "api"
    assert module_key({"frs": "FR-POS-04.9"}, mods) == ("04", mods["POS"]["04"])
    print({p: sorted(g) for p, g in groups.items()}, "->", sum(t["product"] in REPOS for t in data["tasks"]), "tasks to move")
    if "--dry-run" in argv:
        return
    project = argv[argv.index("--project") + 1] if "--project" in argv else None
    base.ENV = {**base.os.environ, "GH_TOKEN": gh("auth", "token", "-u", OWNER).strip()}
    split_products(data, Repo("stery-suite-saas", None).issues, project)
    print("SELA backlog tasks:", sela_backlog(project))


if __name__ == "__main__":
    main(sys.argv[1:])
