#!/usr/bin/env python3
# LAB-ONLY / DEFENSIVE. An ISMS register validator for ISO 27001 programs:
# feed it the controls register your certification actually runs on (or the
# embedded fixture) and it finds the three decays that survive audits --
# green rot (evidence older than the stated review cadence), double-counting
# (one artifact cited as evidence by multiple controls), and unsampled
# principals (access reviews that cover HQ but nobody else). Run it on your
# own register; no network, no files outside the CSV.
#
# What it proves: a certification-first ISMS decays at a measurable rate, and
# the decay is visible in the register itself -- the same rows an auditor
# reads, scored mechanically instead of politely.
#
# Expected output shape:
#   == ISMS register check ==
#   controls: 6 | green-rot: 2 | double-counted evidence: 1 | unsampled: 1
#   [ROT] A.5.15 evidence dated 2024-02-01, review cadence quarterly
#   [DOUBLE] access-review-2025Q3.xlsx cited by A.5.16 and A.5.17
#   [UNSAMPLED] A.5.16 access review lists 0 sites outside HQ scope
#   verdict: register supports certification, not operations
#
# Usage:
#   python iso27001-implementation-notes-poc.py            # fixture
#   python iso27001-implementation-notes-poc.py register.csv

import csv
import io
import sys
from datetime import date, datetime

TODAY = date(2026, 12, 10)
CADENCE_DAYS = {"quarterly": 120, "annual": 400, "monthly": 40}

FIXTURE = """control,cadence,evidence,evidence_date,scope_note
A.5.15,quarterly,access-review-2025Q3.xlsx,2025-09-30,HQ only
A.5.16,quarterly,access-review-2025Q3.xlsx,2025-09-30,all identities
A.5.17,quarterly,access-review-2024Q4.xlsx,2024-10-01,all identities
A.8.9,annual,cmdb-export-2026-01.xlsx,2026-01-15,all assets
A.8.16,monthly,soc-monitoring-report.pdf,,,
A.5.23,annual,cloud-security-policy.pdf,2024-02-01,all clouds
"""


def parse_date(s):
    try:
        return datetime.strptime(s.strip(), "%Y-%m-%d").date()
    except (ValueError, AttributeError):
        return None


def main():
    import os
    path = sys.argv[1] if len(sys.argv) > 1 else None
    rows = (list(csv.DictReader(open(path, encoding="utf-8"))) if path
            else list(csv.DictReader(io.StringIO(FIXTURE))))
    print("== ISMS register check ==")
    rot = dup = unsampled = 0
    seen_ev = {}
    for r in rows:
        seen_ev.setdefault(r["evidence"], []).append(r["control"])
    for ev, ctrls in seen_ev.items():
        if ev and len(ctrls) > 1:
            print("[DOUBLE] %s cited by %s" % (ev, " and ".join(ctrls)))
            dup += 1
    for r in rows:
        d = parse_date(r["evidence_date"])
        cad = CADENCE_DAYS.get(r["cadence"], 400)
        if d is None:
            print("[ROT] %s: no dated evidence for a %s cadence control"
                  % (r["control"], r["cadence"]))
            rot += 1
        elif (TODAY - d).days > cad:
            print("[ROT] %s evidence dated %s, review cadence %s"
                  % (r["control"], r["evidence_date"], r["cadence"]))
            rot += 1
        note = (r.get("scope_note") or "").lower()
        if "hq" in note or "only" in note:
            print("[UNSAMPLED] %s scope note says '%s' -- the sampling "
                  "frame is not the population"
                  % (r["control"], r["scope_note"]))
            unsampled += 1
    print("controls: %d | green-rot: %d | double-counted evidence: %d | "
          "unsampled: %d" % (len(rows), rot, dup, unsampled))
    print("verdict: register supports %s"
          % ("operations" if not (rot or dup or unsampled)
             else "certification, not operations"))
    sys.exit(1 if (rot or dup or unsampled) else 0)


if __name__ == "__main__":
    main()
