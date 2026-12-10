# ISO 27001 implementation: a management system for being honest about risk

Ask a CISO to name the last decision their ISMS changed. Most cannot, and that answer is the whole audit. ISO 27001 is not a security program -- it is a management system for being honest about risk, and the organizations that fail it operationally are the ones that treat it as a documentation exercise. I have sat on both sides: as the red-teamer whose findings make a mockery of a certificate on the wall, and as the team lead who has to make controls real inside a large telco where the certificate matters commercially. Twelve years in, my position is fixed: an ISMS is only as good as the moment when it changes a decision, and most implementations cannot point to a single one. These notes are how I implement and audit 27001 so that it does -- written from the attacker's side of the fence, because the standard's value is measured by the findings it prevents, not by the audit it passes.

## The risk assessment is the product; the certificate is a side effect

Clauses 6.1.2 and 6.1.3 (risk assessment and risk treatment) are where implementations live or die, and the failure mode is always the same: a register built top-down from a template, scoring "reputational damage: high" in cells nobody can trace to an asset, a threat actor, or a control. My method is asset-driven and threat-informed. Inventory the asset classes that actually carry the business -- for a telco, the HSS and subscriber data, the OSS/BSS stack, the interconnect and roaming gateways, the network management plane. Per class, identify the realistic threat paths from the actors that actually target that sector. Score risk as the product of that path's likelihood and impact -- not as a feeling about the word "reputation." The register that results is smaller, harder-hitting, and defensible in an audit, because every row answers "how would this happen" with a concrete mechanism. The Statement of Applicability -- the Annex A mapping, now 93 controls in the 2022 revision across organizational, people, physical, and technological themes -- then becomes a consequence of the register instead of a wish list. That traceability is the single biggest maturity signal an auditor looks for: does the SoA trace to risk, or to the template? And there is an effect nobody prices: a mechanism-grounded register survives its authors, because a new risk owner can re-derive each row from the mechanism; a template register survives only until the next re-organization deletes its institutional memory.

## Where implementations actually break: the collision points

Annex A's technological and supplier controls are where ISMS claims and red-team findings collide. The three most common, all of which I have exploited in engagements against certified organizations. Access control (A.5.15 through A.5.18 in the 2022 numbering): claimed via policy, reality is standing domain-admin groups with no joiner-mover-leaver linkage -- the fix is not a policy edit but an access-review process with sampled evidence, and it is exactly what I walk through when the reviews do not exist. Logging and monitoring (A.8.15): claimed as "SIEM deployed," reality is a SIEM with no detection content mapped to the risk register -- the honest implementation maps detections to register rows so every high risk has a detection or a documented, signed acceptance. Supplier security (A.5.19 through A.5.23): claimed by contract clause, reality is an outsourced OSS integrator holding a VPN account and a domain-level service credential -- the fix is inventorying third-party access like first-party access, with the same review cadence. None of these are exotic. They are the three seams where certificate and compromise diverge, and the uncomfortable truth underneath is that 27001's structure is sound but every control is implemented by a person with a deadline -- the ISMS's real quality metric is whether anyone caught the implementer's shortcut.

## The 2022 revision changed the parts practitioners use

The 2022 revision is not a renumbering exercise. It consolidated 114 controls into 93, added 11 new controls, and the operationally significant ones are cloud services (A.5.23 -- finally an explicit acknowledgment that cloud is a shared-responsibility contract, not a hosting decision), threat intelligence (A.5.7), and ICT readiness for business continuity (A.5.30). For teams implementing now: treat A.5.7 as the control that legitimizes feeding external threat intel into both the risk assessment and the detection content -- that loop is what makes the ISMS threat-informed rather than template-driven, and it is the loop my own engagement reports should plug into. Treat A.5.30 as the control that finally asks whether the network and its people can actually operate during an incident, which in my world is the difference between a tested runbook and a laminated one. And treat the leadership emphasis (clause 5) as the mechanism to get decisions: the standard requires demonstrably engaged top management, which in practice translates to the CISO being able to demand resource trade-offs using the standard's own language. The revision also sharpened the metadata on each control (attribute tables: control type, InfoSec properties, cybersecurity concepts, operational capabilities) -- use them, because a control tagged "detect" that your organization cannot staff is a risk decision pretending to be a control decision.

## The metric problem: what you measure is what you get

Before the metric discussion, the artifact that separates a live ISMS from a dead one in my audits -- a traceability check any engineer can run against their own SoA:

```
# ISMS traceability spot-check (run before the auditor does)
1. pick any Annex A control marked "implemented" in the SoA
2. name the register risk row it treats            -> no row = wish list
3. name the owner and the last review date         -> no date = decoration
4. name the telemetry that would detect its failure -> no telemetry = claim
5. show one decision it changed in the last year    -> nothing = dead ISMS
```

On the telemetry side, the check that pairs with it is equally cheap. Pull the privileged-group membership and diff it against the last signed access review:

```
# who is in Domain Admins right now, vs who the review approved
net group "Domain Admins" /domain
# and the recent membership-change events (4728/4732/4756)
wevtutil qe Security "/q:*[System[(EventID=4728)]]" /c:20 /rd:true /f:text
```

The deepest implementation failure I encounter is a metric set that rewards the wrong behavior. Patch-compliance percentage rewards patching the easy hosts. Awareness-training completion rewards attendance, not judgment. Policies published rewards documentation volume. A metrics overhaul is the highest-impact change I make when leading an ISMS: measure detection efficacy (what fraction of red-team objectives triggered a detection, and the alert-to-decision latency), measure register accuracy (how many register rows did the last pentest validate, invalidate, or force to change), and measure decision latency (how long between a control failing and someone acting). These are harder numbers, and they are the ones that predict whether the certificate protects anything. My audit tell, again: ask the CISO to name the last decision the ISMS changed, and to show me the evidence. Organizations where that question has a crisp answer are the ones whose budget conversations are grounded; where the answer is a policy PDF, it is compliance theater, and the red-team results will eventually say so more loudly than I can.

| Claim in the SoA | Attacker-visible reality | Verification artifact that settles it | Typical gap cost |
|---|---|---|---|
| A.5.15 access reviews "quarterly" | standing privileged groups, alumni members | sampled review evidence + AD `adminCount` diff | High |
| A.8.15 "SIEM deployed" | no rules mapped to register risks | rule-to-risk traceability matrix | High |
| A.5.20 supplier policy | integrator VPN + service credential | third-party access inventory w/ owners | Critical |
| A.8.8 vuln management | scan covers 60% of estate, no exception log | coverage report vs asset inventory | Medium |
| A.5.30 continuity | runbook untested since certification | last test report + gaps closed | Medium |

## Making it survive contact with reality

The practices that keep an ISMS alive, from teams I have watched succeed: the risk register is reviewed on incident and pentest output, not just annually on schedule -- every engagement report I deliver should generate register updates, and in healthy organizations it does, within a quarter, with named owners. Internal audit (clause 9.2) is performed by someone who reads technical reality, not someone who verifies the document exists; the difference is visible in whether audit findings reference systems or only clauses. Management review (9.3) produces decisions you can name -- "we accepted X because control cost exceeded exposure, signed, dated" -- rather than minuted attendance. The certification audit is treated as a snapshot, and the surveillance audits do the real work. A pattern worth recording from the certified-organization breaches I have responded to or assessed: they were not usually lying -- they certified a moment, then stopped deciding. The maintenance cadence is the standard's actual demand, and it is also the part no template provides, because a template cannot decide anything.

## Defender section: telemetry that proves the ISMS is alive

What remains observable when the ISMS works: evidence, not documents. The concrete instrumentation I recommend to every client implementing 27001: privileged-access telemetry (Windows 4672/4624 correlations, PAM session recordings, group-membership change events 4728/4732/4756) diffed against the access-review evidence the SoA claims; detection coverage mapped one-to-one onto register rows with a last-triggered timestamp -- a rule never triggered in a year is either perfect or dead, and the drill cadence decides which; third-party access logs (VPN authentications by account class, service-account logon patterns 4624 type 5) reviewed on the same quarterly cycle as first-party access; and the pentest-to-register loop tracked as a metric, not a ritual. The asymmetry that defines the whole standard: attackers verify your controls empirically and continuously; certification verifies them once, by sampling. The ISMS is alive exactly as long as your internal evidence loop runs faster than theirs.

ISO 27001 does not make you secure -- it makes you document whether you are, and the value lives entirely in whether that documentation ever changes a decision before an attacker does.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
