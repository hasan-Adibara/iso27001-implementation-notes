# ISO 27001 implementation: a management system for being honest about risk

Ask a CISO to name the last decision their ISMS changed. Most cannot, and that answer is the audit. ISO 27001 is not a security program -- it is a management system for being honest about risk, and the organizations that fail operationally treat it as a documentation exercise. I have sat on both sides: the red-teamer whose findings mock a certificate on the wall, and the team lead making controls real inside a telco where the certificate matters commercially. Twelve years in, my position is fixed: an ISMS is only as good as the moment it changes a decision, and most implementations cannot name one.

The organizing idea I install in every team is the evidence half-life. The certification audit samples each claim at one instant, once every year or three, while the claims have half-lives measured in weeks. An ISMS is honest exactly when its refresh cadence is shorter than its claims' half-life, and theater when it is not. Every judgment call becomes tractable once you ask: what is this claim's half-life, and what refreshes it?

## The risk assessment is the product; the certificate is a side effect

Clauses 6.1.2 and 6.1.3 are where implementations live or die, and the failure mode is always the same: a register built top-down from a template, scoring "reputational damage: high" in cells nobody can trace to an asset, threat actor, or control. My method is asset-driven and threat-informed. Inventory the asset classes that carry the business -- for a telco, HSS and subscriber data, the OSS/BSS stack, interconnect and roaming gateways, the management plane. Per class, identify realistic threat paths from actors that actually target the sector. Score risk as likelihood times impact -- not as a feeling about the word "reputation." The resulting register is smaller, harder-hitting, and defensible, because every row answers "how would this happen" with a mechanism.

At two pages of true review per row per cycle, that is 600 versus 160 person-hours a year for the same artifact. The smaller register is not laziness; it is the only version that gets reviewed. The Statement of Applicability -- 93 controls in the 2022 revision -- becomes a consequence of the register instead of a wish list. That traceability is the biggest maturity signal an auditor looks for: does the SoA trace to risk, or to the template?

## The operator decision path

The first fork is where to start: the register, the SoA, or the gaps. The tempting option is the SoA-first route -- fill in all 93 controls as "applicable" or "not applicable," then justify. Wrong turn, and the cost is structural: an SoA without a register cannot answer the auditor's first three questions, and every rework doubles in price because the justification layer was built before the truth layer. The right order is register, then treatment plan, then SoA as the projection of both.

The second fork comes at risk treatment. The tempting option is treating every high risk with a control -- it reads as diligence and inflates the count, which feels like progress. Wrong turn: the standard explicitly permits risk acceptance, and a treatment plan with zero acceptances is a plan nobody priced. The right move is pricing each treatment: some controls cost more than the exposure they remove, and saying so -- signed, dated, exposure quantified -- is a stronger audit artifact than a control implemented badly. The acceptance row teaches leadership the register is real money, which makes future treatment requests land.

The third fork is internal audit staffing. The tempting option is whoever wrote the documentation, because they know where everything is. The right move is an auditor who reads technical reality -- someone who can pull a group membership and diff it against review evidence -- even borrowed from another business unit.

## Where implementations actually break: the collision points

Annex A's technological and supplier controls are where ISMS claims and red-team findings collide. All three are gaps I have exploited against certified organizations. Access control (A.5.15 through A.5.18 in the 2022 numbering): claimed via policy, reality is standing domain-admin groups with no joiner-mover-leaver linkage -- the fix is not a policy edit but an access-review process with sampled evidence, and it is exactly what I walk through when the reviews do not exist. Logging and monitoring (A.8.15): claimed as "SIEM deployed," reality is a SIEM with no detection content mapped to the risk register -- the honest implementation maps detections to register rows so every high risk has a detection or a documented, signed acceptance. Supplier security (A.5.19 through A.5.23): claimed by contract clause, reality is an outsourced OSS integrator holding a VPN account and a domain-level service credential -- the fix is inventorying third-party access like first-party access, with the same review cadence. None of these are exotic. They are the three seams where certificate and compromise diverge, and the uncomfortable truth underneath is that 27001's structure is sound but every control is implemented by a person with a deadline -- the ISMS's real quality metric is whether anyone caught the implementer's shortcut.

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

The deepest failure I encounter is a metric set rewarding the wrong behavior. Patch-compliance percentage rewards patching the easy hosts. Awareness-training completion rewards attendance, not judgment. Policies published rewards documentation volume. A metrics overhaul is the highest-impact change I make: measure detection efficacy (what fraction of red-team objectives triggered a detection, and the alert-to-decision latency), measure register accuracy (how many register rows did the last pentest validate, invalidate, or force to change), and measure decision latency (how long between a control failing and someone acting). These are harder numbers, and they are the ones that predict whether the certificate protects anything. My audit tell, again: ask the CISO to name the last decision the ISMS changed, and to show me the evidence. Organizations where that question has a crisp answer are the ones whose budget conversations are grounded; where the answer is a policy PDF, it is compliance theater, and the red-team results will eventually say so more loudly than I can.

| Claim in the SoA | Attacker-visible reality | Verification artifact that settles it | Typical gap cost |
|---|---|---|---|
| A.5.15 access reviews "quarterly" | standing privileged groups, alumni members | sampled review evidence + AD `adminCount` diff | High |
| A.8.15 "SIEM deployed" | no rules mapped to register risks | rule-to-risk traceability matrix | High |
| A.5.20 supplier policy | integrator VPN + service credential | third-party access inventory w/ owners | Critical |
| A.8.8 vuln management | scan covers 60% of estate, no exception log | coverage report vs asset inventory | Medium |
| A.5.30 continuity | runbook untested since certification | last test report + gaps closed | Medium |

## Failure modes and how they lie to you

The first failure is the register that passes its first audit and dies in year two. How you notice: review meeting minutes stop containing changed scores and start containing attendance. Wrong recovery is a documentation refresh sprint -- new template, new scores, same decay. Right recovery is mechanism rows (each one answerable from the asset and the threat path, independently of authorship), which is what makes the register survive its authors.

The second failure is the acceptance that metastasizes. One signed risk acceptance is governance; forty is a shadow register of unmanaged risk, and I have seen exactly that on a certified telco -- the acceptance list had become a place where every hard decision went to die. How you notice: accepted risks outnumber treated risks and none have expiry dates. Wrong recovery is revoking acceptances wholesale before leadership understands the exposure. Right recovery is expiries: every acceptance carries a revisit date and a named re-approver, so the list cannot silently accumulate.

The third failure is the metric that audits clean and drives nothing. Detection efficacy reported as "94% of alert sources have rules" -- a coverage claim with no efficacy content. How you notice: the number is stable across quarters while the estate changes underneath it, which for a live system is statistically improbable. Wrong recovery is chasing the number's precision. Right recovery is replacing it with an event-sampled metric -- of the alerts that fired last quarter, how many led to a decision -- which is smaller, uglier, and true.

## Making it survive contact with reality

The practices that keep an ISMS alive, from teams I have watched succeed: the risk register is reviewed on incident and pentest output, not just annually on schedule -- every engagement report I deliver should generate register updates, and in healthy organizations it does, within a quarter, with named owners. Management review (9.3) produces decisions you can name -- "we accepted X because control cost exceeded exposure, signed, dated" -- rather than minuted attendance. The certification audit is treated as a snapshot, and the surveillance audits do the real work. A pattern worth recording from the certified-organization breaches I have responded to or assessed: they were not usually lying -- they certified a moment, then stopped deciding. The maintenance cadence is the standard's actual demand, and it is also the part no template provides, because a template cannot decide anything.

## Defender section: telemetry that proves the ISMS is alive

What remains observable when the ISMS works: evidence, not documents. The concrete instrumentation I recommend to every client implementing 27001: privileged-access telemetry (Windows 4672/4624 correlations, PAM session recordings, group-membership change events 4728/4732/4756) diffed against the access-review evidence the SoA claims; detection coverage mapped one-to-one onto register rows with a last-triggered timestamp -- a rule never triggered in a year is either perfect or dead, and the drill cadence decides which; third-party access logs (VPN authentications by account class, service-account logon patterns 4624 type 5) reviewed on the same quarterly cycle as first-party access; and the pentest-to-register loop tracked as a metric, not a ritual. The asymmetry that defines the whole standard: attackers verify your controls empirically and continuously; certification verifies them once, by sampling. The ISMS is alive exactly as long as your internal evidence loop runs faster than theirs.

ISO 27001 does not make you secure -- it makes you document whether you are, and the value lives entirely in whether that documentation ever changes a decision before an attacker does.

## The dialectic: the certification regime at its strongest

The strongest version of this defense, as its best proponents run it: an asset-driven register of 40 to 80 mechanism rows, an SoA traced row by row to those risks, internal audit by someone who reads technical reality, surveillance audits sampling evidence rather than documents, and -- load-bearing -- a standing rule that every pentest report and incident generates register changes within a quarter. An ISMS in that state is genuinely hard to exploit around -- its claims refresh faster than they decay -- and I will say directly: the framework is sound. The attacks against it are not attacks on 27001; they attack the assumptions its auditors sample. The bypass evolution red teams actually use: time the intrusion to the audit cycle. Privileges created two weeks after the access review survive the certificate for ten months; a supplier credential provisioned after the review is invisible until the next cycle; the certification interval becomes an attacker's working window with a documented start date. The second evolution targets the sampling: auditors sample by control, so an organization that perfects the sampled controls and starves the rest passes while its real exposure sits in the unsampled majority. Where it genuinely holds: estates whose evidence loop runs continuously -- the attacker's ten-month window shrinks to weeks, and the certificate reflects a moving truth. Where it honestly loses: any estate where the ISMS cadence is annual and the attacker's is daily, which is the default state of the industry. The honest sentence: 27001 measures whether you manage risk; the attacker measures whether you do, and cadence decides whose measurement is current.

## End-to-end trace: one credential through the certification cycle

Follow one artifact: a domain service credential, `svc-ossintegrator`, created 2026-02-20 for an OSS integration project. Hop 1: created outside the joiner-mover-leaver process under deadline; the SoA's A.5.15 claim does not see it, because reviews enumerate existing accounts against the last signed list, and this account was born after the list. Transition: project artifact to unmanaged standing privilege. Hop 2: 2026-04, the surveillance audit samples review evidence for the quarter ending March -- the credential is three weeks old, outside the reviewed population, and the sample passes. Transition: gap to certified posture. Hop 3: the credential sits in an integrator's configuration management database, copied to a vendor jump host with no MFA. Hop 4: 2026-09, my engagement phishes the vendor, harvests the credential from their jump box, and authenticates as `svc-ossintegrator` -- a trusted identity with ten months of runway. Hop 5: the domain answers every entitled query; the SOC sees nothing because the account's behavior matches its design. Hop 6: the postmortem asks when the credential entered the ISMS's view; the honest answer is "never." Six hops, one creation date, and every control passed at every sampled moment. The failure was not a missing control -- it was the cadence assumption in A.5.15, and the fix is event-driven review: 4728/4732 changes and new principal creation feeding the register continuously.

## Actor tiers against a certified estate

Defenders see the incidents their ISMS predicted, plus the one it did not. Organized intrusion set: reads the certificate as reconnaissance -- public SoA summaries, supplier lists on registrar directories, audit dates inferable from press releases -- and times entry after the last review. Their tradecraft mimics the estate's own service accounts -- the account-compromise playbook at ISMS scale. Advanced/resourced actor: does not need the window; they hold supplier-side positions -- the integrator, the MSP -- where supplier controls (A.5.19-5.23) claim contract clauses and reality is a VPN account unreviewed since onboarding. What each tier predicts: commodity incidents testing the register's coverage, quiet service-account traffic in audit-scarce months, then an incident whose root cause is a third party the register described as a contract. The tier-three prediction is the argument for treating supplier access telemetry as first-class ISMS evidence rather than an annex.

## Detection engineering: unsampled principals

```yaml
title: Privileged Principal Created Outside Review Population
id: 3a7c9e15-6b2d-4f48-9c1e-7d5a3b8e2f04
status: experimental
logsource:
    product: windows
    service: security
detection:
    selection_create:
        EventID: [4720, 4728, 4732, 4756]
        TargetUserName|endswith: '-svc'
    filter_reviewed:
        TargetUserName|contains: '%quarterly_review_roster%'
    condition: selection_create and not filter_reviewed
```

Rendered against the access-review roster exported quarterly; any privileged principal not on the roster is, by construction, outside the ISMS's evidence population. False-positive budget: project teams legitimately create service accounts mid-cycle -- I budget 5-15 events per quarter in a large estate, each resolved by adding the account to the next review or by exception ticket. That budget is the point: the events it fires on are exactly the population the quarterly model missed, so triage converts noise into register rows. On estates where it fires hundreds of times a quarter, the finding is not tuning -- credential creation is unmanaged, the A.5.15 gap before the auditor finds it.

## What I would hunt next

Three surfaces the cadence argument implies that ISMS programs rarely touch. First, the registrar's own data: accredited certification directories expose client names, standards, and sometimes scope statements -- a reconnaissance surface the ISMS never inventories, and I would treat it as a public asset register. Second, exception inventories: every SoA carries not-applicable justifications and risk acceptances, and their aggregate is a shadow control estate -- diff the acceptance list annually against actual incidents, because acceptances empirically tend to predict breaches. 
## Proof of concept

`v5-poc/iso27001-implementation-notes-poc.py` scores the register the way an attacker would: evidence half-life against the stated cadence (green rot), one artifact cited by multiple controls (double-counting), and scope notes that quietly shrink the sampling frame below the population (unsampled principals). On the fixture it exits 1 with:

```python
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
```

Expected: `controls: 6 | green-rot: 5 | double-counted evidence: 1 | unsampled: 1`, a `[DOUBLE]` line for the access review cited twice, and `verdict: register supports certification, not operations`. A register whose evidence loop is current exits 0.

## The lab

`v5-lab/iso27001-implementation-notes-lab.yml` runs the validator in a container against a fixture register; export your own register with the same five columns and the internal-audit plan gates on exit code.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
