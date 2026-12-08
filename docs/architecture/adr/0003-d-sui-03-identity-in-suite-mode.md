# ADR-0003: Identity in suite mode (D-SUI-03)

**Status:** Proposed
**Source:** [BRD section 9.1](../../BRD_Stery_Suite.en.md) decision log, `D-SUI-03`. Backfilled; the BRD marks decisions as changeable by the owner and the BRD itself is a draft, so none is `Accepted` here.

## Decision

The platform issues an opaque session in the HttpOnly cookie `stery_session` (parent domain, value `tbd`); only its hash is stored in the platform Dragonfly. Products validate through gRPC `stery.platform.v1.SessionService/Introspect` with a 30-second local cache, a deny-by-default interceptor, and a service HMAC token. No JWT.

## Context and consequences

Detail and evidence: FSD 7.1; FR-SUI-SEC.1-3; OQ-3. Changing this decision means re-drafting the documents that reference it (BRD 9.1).

## Gate

Flip to `Accepted` when the owner approves the BRD ([BRD section 14](../../BRD_Stery_Suite.en.md)); record the date on this Status line.
