# Security team leadership: your product is the client's decision quality, not your exploits

I have worked with analysts who could chain Kerberos attacks in their sleep and still ran teams that delivered late, shallow, or both. The lesson took me years to articulate: a pentest team does not fail on technical skill. It fails on handoffs -- scoping to execution, execution to reporting, reporting to the client's remediation loop. Every one of those handoffs is a people problem wearing a process costume.

If you lead an offensive team, your actual product is not exploits; it is the client's decision quality after your report lands, and decisions are made by humans who are tired, political, and measurement-pressured. Everything I do as a lead follows from that definition of the product.

## Engagement staffing is a risk decision, not a calendar problem

The instinct is to staff by availability: whoever is free gets the test. That instinct quietly destroys report quality, because exploitation is the cheap half of the work. Anyone with a good cheatsheet can confirm ESC1 on a misconfigured AD CS template. The expensive half is knowing that the same template, in a telecom with three merged AD forests, is probably reachable from the partner-forest trust you found on day one -- and structuring the test so the client learns the chain, not the node. I staff engagements in pairs: one operator who hunts, one who writes, and I rotate the roles deliberately. Juniors who only ever hunt become tool operators; juniors who only ever write become out of date. The rotation is a capability investment that costs maybe ten percent of throughput on any single engagement -- cheap insurance against the day your senior operator resigns and takes the institutional memory of your biggest client with them. The effect most leads miss: staffing shapes what the client believes about their own risk. If your junior finds the pre-auth RCE but misses the chain into the payment segment, the client fixes the RCE, feels safer, and their mental model of the attack surface is now worse than before you arrived. A test that finds the loud thing and not the connected things actively miscalibrates your customer. That is why I scope senior review into the middle of an engagement, not just the end -- halfway through, I sit with the operator and ask: what have we assumed but not verified?

## The finding-to-fix funnel: a mental model for where the team leaks value

The frame I use to organize everything a pentest team does is **the finding-to-fix funnel**: every engagement produces raw discoveries, and value leaks at each stage between discovery and the client's actual change -- so a lead's job is to instrument the funnel and staff the stages, not just the hunting. The stages and their leak rates, from my own archive: discovery-to-confirmation leaks when an operator cannot articulate why a finding matters (the bug is real and dies in the daily standup, unraised); confirmation-to-report leaks during the write-up window (findings rot, environments change, the draft sits); report-to-debrief leaks when the fix owner is not in the room; and debrief-to-fix leaks on ownership ambiguity -- "who fixes this" disputes kill more remediations than technical disagreements ever have. The payoff is resource allocation: most leads staff the top of the funnel heavily (skilled hunters) and starve the middle, which is backwards, because hunting is the stage with the most substitutes (tools, methodology, a second operator) and the reporting stage has none. When I diagnose a struggling team, I map their last three engagements onto the funnel and look for the narrow stage -- it is almost never the hunting. The model also reframes the classic lead error, the hero operator: a hunter who finds ten flaws and articulates none of them leaks at stage one, while a moderate hunter who writes like a consultant delivers fixes. Rotation between hunting and writing is how you build the balance instead of hiring for it and hoping.

## The debrief is where the engagement actually pays out

A finding without an accepted story behind it gets deprioritized. A finding the client's own engineer reproduced in front of their manager gets fixed. Where does a team actually break? Not on tooling -- the debrief is where that transfer happens, and most teams treat it as a formality. I run debriefs with a hard rule: no blame for how the finding got in, full attention on why it survived. The language matters: "you left this exposed" ends the conversation; "here is the path an attacker takes from the guest Wi-Fi to your domain admin, and here is the one control that would have broken it" starts a budget conversation. When I demo the chain live -- one terminal, real environment, staged credentials -- the room stops negotiating severity and starts asking how fast they can change things:

```
# debrief demo discipline (30 seconds per hop, rehearsed the day before)
secretsdump.py corp.local/jdoe@10.1.2.3            # hop 1: foothold -> creds
GetUserSPNs.py corp.local/jdoe -request            # hop 2: kerberoast svc
psexec.py corp.local/administrator@10.1.4.5        # hop 3: the point made
```

Structure it in three movements: what we did, what an attacker gains, what we change first. Never more than forty-five minutes, because attention dies after that. And always bring the fix owners into the room. The most common debrief failure is briefing security leadership while the engineer who owns the box hears about it two weeks later through a ticket queue. The engineer is your ally -- they patched in thirty minutes last time, and that speed is a trust asset: when an incident comes and you tell the CEO "this team remediates in hours, not weeks," you are quoting their track record.

## The operator's decision path: leading through the forks nobody documents

Leading an offensive team is a sequence of forks, and the tempting options are reliably wrong. **Fork one: the strongest technical person asks to lead.** The tempting move is to promote them -- expertise should compound, and the title is the obvious recognition. Wrong turn, and the mechanism is worth spelling out: the skills that make a great operator (depth-first obsession, low need for closure, tolerance for rabbit holes) are nearly the inverse of what delivery leadership needs (breadth, interruption tolerance, saying no to interesting work); promoting your best hunter typically costs you a great hunter and gains you a mediocre lead. The right move is a technical-track role with equivalent standing and pay. **Fork two: a client asks you to soften a finding.** The tempting move is to accommodate -- the relationship pays the bills, the finding is arguable, one adjective will not hurt. Wrong turn: the first softened sentence sets the exchange rate, and operators who learn their work gets edited for comfort start self-censoring in the field, a capability loss no revenue recovers. The right move is to hold the vector and offer the environmental-modifier process instead. **Fork three: an engagement's window is half gone and the operator has one finding.** The tempting move is to extend or escalate pressure on the operator. Wrong turn: low yield at mid-engagement is usually a scoping or environment problem, not an effort problem, and pressure produces noise findings that burn the credibility the report needs. The right move is the mid-engagement review -- "what have we assumed but not verified" -- because the honest answer in a low-yield engagement is almost always a pivot: the testable surface is elsewhere, and the lead's job is to move the hours, not to squeeze the operator.

## Two lies the board exposes

We run engagement work through a board like any delivery team: findings as tickets, retests as sprints, client questions as tracked work. What the board actually does for a security team is expose two lies. First, the lie of "we'll write it up at the end": if the finding is not ticketed the day it is confirmed, it does not exist -- and the report becomes a two-week archaeology project nobody funds. Second, the lie of retest debt: clients accumulate "we'll get to it this quarter" items, and without a visible aging column nobody sees the backlog of confirmed, unmitigated, exploitable issues growing. I make retest aging a standing agenda item in every client check-in. Tickets do not fix anything by themselves; they make avoidance expensive enough to notice.

Inside the team, I read the board differently than a delivery manager would. A ticket blocked for three days is a mentoring signal -- someone does not know how to articulate what they found, or is afraid their finding is wrong. Both are coachable in fifteen minutes. The board is my early-warning system for confidence problems in juniors, which is the real meaning of mentoring here: you are not teaching people to run tools, you are teaching them to trust their own read of a system and defend it in a room full of skeptical engineers. The aging query I run every Monday:

```
# Monday mirror: what the board says that nobody wants said
open_retest_aging() {
  # retest items older than their client's own SLA
  jq -r '.[] | select(.type=="retest" and .age_days > .sla_days)
         | [.key, .client, .age_days] | @tsv' board.json
}
# every row is a confirmed, exploitable issue the client has decided
# to live with -- and a conversation I am obligated to schedule
```

The role matrix I manage against:

| Team role | Failure mode if only this | Rotation cost | Capability gained |
|---|---|---|---|
| operator (hunts) | tool operator, no narrative | ~10% throughput | writing depth, client language |
| writer (documents) | skills go stale | ~10% throughput | fresh tradecraft, live testing |
| lead (both reviews) | bottleneck | review hours | calibrated findings, chain logic |

## The arithmetic of team capacity

Some honest numbers bound the leadership decisions. A senior operator's effective testing throughput on a mid-size engagement is roughly four to five productive hours a day once meetings, write-ups, and context switches are counted -- a two-week engagement is about fifty operator-hours, and every hour of interruption comes out of exploitation depth, not slack. The same math prices senior review: my mid-engagement review costs one to two hours and redirects the test's remaining fifty percent often enough that it is the highest-yield hours I spend. Retention math belongs here too: replacing a senior operator costs six to nine months of effective capacity -- so the cheap interventions (rotation, visible remediation outcomes, public credit) should be evaluated against a six-month vacancy, not against zero.

## QA the report like it is exploit code

We fuzz our payloads but we do not proofread our reports, and the report is the only artifact the client ever sees. My QA bar: every finding has a reproduction another operator could follow without asking a question, an impact statement written in the client's business language, and a remediation the fix owner can act on without a meeting. The pattern in the reports that got the best client response is boring and consistent: fewer findings, deeper stories, each tied to a named owner and a concrete control. A twenty-five-finding report gets skimmed; a seven-finding report with a convincing kill chain gets a budget line. The QA checklist is short enough to actually run: does every reproduction work from a clean VM; is every severity arguable from its CVSS vector; does every finding name its fix owner; does the executive brief contain one sentence that could not have been written without the test? A fifth check catches the error I most often see in other teams' reports: is every finding still true at delivery? A finding verified on day two but delivered on day twenty without re-verification is a credibility risk disguised as a report.

## Where teams fail, and how the lead notices in time

Team failure announces itself in leading indicators. **The board shows a ticket blocked for days on a junior's engagement.** Wrong recovery: unblock it yourself. Right recovery: fifteen minutes of questioning until they either articulate the finding or discover it is wrong; both outcomes are wins. **A senior operator's findings stop appearing in client fixes.** You notice in the remediation tracking, months later. Wrong recovery: push the client harder. Right recovery: look at the funnel -- the operator may be finding real things and failing to narrate them; the fix is pairing, not pressure. **The debrief room is quiet.** Wrong recovery: declare it a success because nobody objected. Right recovery: treat silence as a delivery failure -- a room that asks nothing understood nothing, and the fix is the live demo plus the fix owners present. **Your best operator gives notice.** Wrong recovery: counteroffer and hope. Right recovery: the rotation system you should have been running is the mitigation -- if the institutional memory of your biggest client lives in one head, the loss was scheduled the day you stopped rotating. **A report ships and a finding fails the client's validation.** Wrong recovery: quietly correct the finding and apologize. Right recovery: correct it loudly, re-verify every sibling finding from the same engagement, and tell the client what changed in your QA -- one failed validation handled well is recoverable; a pattern ends the relationship. The meta-signal: team failures surface in artifacts (boards, reports, rooms) long before anyone says anything, and a weekly hour of reading them with suspicion is the cheapest early-warning system the job offers.

## Build the team you will need in three years

Hiring for the current stack gets you a team that ages with the stack. I hire for reconstruction ability: give someone an unfamiliar environment and watch how they build a mental model of it. Tool fluency is trainable in months; the discipline of forming and discarding hypotheses is not. And I protect the mandate explicitly: my team tests the way attackers behave, which means some findings will be embarrassing to whoever configured the thing. The lead's real job is absorbing that political pressure so operators never self-censor in the field.

One admission from the leadership side, stated honestly: the retention risk in offensive teams is not money -- it is meaning decay. The best operators leave when they conclude their findings change nothing, and that conclusion is produced by the client's inaction plus the lead's silence about it. Tracking remediation outcomes as a first-class team metric, and celebrating the fixes in team meetings, is the cheapest retention program I know.

Technical brilliance is rentable, but trust is not -- the team's real asset is that the client believes what you tell them, and you spend or earn that belief in every debrief, every report, and every patch cycle.

## The dialectic: the strongest argument says teams should be smaller, more automated, and paid per decision -- and it fails at the last mile

The argument is seductive: automation covers the mechanical layers, senior people cost too much to keep busy, and decision-as-a-service models let you buy expertise by the hour. It holds until the last mile -- the hour when the engagement goes sideways, the client's SOC patches mid-test, the report must be defended in a room full of engineers -- and the last mile is where the money and the reputation are won. What fails specifically? Automation cannot renegotiate scope; a per-decision model fragments accountability; a small team with no slack turns every sick day into a delivery risk. The counter-position this file lands on: automate the supply chain (evidence, reporting, scanning), keep the decision capacity human and staffed with slack, and measure the team by its funnel -- findings verified, accepted, fixed -- rather than by utilization. The open edge: where is the boundary between supply chain and last mile? It moves as tooling improves, and the leadership skill here is re-drawing that boundary honestly each year rather than defending last year's org chart. The funnel metric is how the re-drawing gets evidence instead of opinion.

## End-to-end trace: one engagement from scoping call to client change, as a staffing problem

Follow the engagement and the leadership decisions inside it. (1) Scoping -- the lead prices the engagement in decision-hours, not days: how many authorization seams, how many forks where judgment decides the outcome; the estimate determines seniority mix, and a junior-heavy plan on a seam-heavy scope is the staffing version of a mis-scope. (2) Staffing -- the assignment pairs every junior with a named reviewer for artifacts, and the pair's capacity is booked below 80% because the remaining 20% is where QA, incidents, and client surprises live. (4) The debrief -- the funnel numbers are reviewed per operator: findings proposed, verified, accepted, fixed; the ratios, not the counts, are the coaching material. (5) Report QA -- the lead reads the report like exploit code: can I reproduce each claim from its artifact? Two findings fail the read and go back, and the rework happens before the client ever sees them. (6) Delivery -- the lead presents or attends; the room's questions are logged, and each becomes a follow-up with an owner, because unlogged questions are how clients drift. (7) Retrospective -- the staffing deltas feed the next scoping model; the estimate improves only if someone owns it, and that someone is the lead. Seven steps, and five of them are decisions the org chart either enabled or prevented -- which is why the staffing decision is the engagement's first technical decision.

## Actor tiers on the same weakness

A body-shop leader staffs by availability and measures utilization; their engagements look efficient on the timesheet and leak value at the seams, visible only as client churn. A professional lead runs the funnel and the pair model, and their compounding advantage is the debrief loop -- each engagement makes the next estimate sharper.

## Detection artifact: the funnel-leak metric

```text
# management_artifact: finding-to-fix funnel with leak attribution
# intent: locate where the team loses verified value, per quarter
DATA:      per finding: proposed, verified, accepted, fixed, retested,
           reopened, dismissed-with-reason
STAGE-A:   proposed->verified loss = evidence-bar failures (QA/review issue)
STAGE-B:   verified->accepted loss = impact framing or client trust issue
STAGE-C:   accepted->fixed loss = remediation friction (escalate to client
           leadership with the latency trend, not a nag email)
STAGE-D:   fixed->verified-fix loss = retest discipline gap (own internally)
REVIEW:    quarterly, per operator and per client; the ratios are coaching
           and scoping inputs, not performance ratings
RULE:      every dismissal carries a reason string; reasonless dismissals
           are the leading indicator of a broken client relationship
```

STAGE-B is the one leaders misread: it is almost never the client's stubbornness and usually the report's framing, which is fixable and cheap.

## What I would hunt next

Two threads. First: decision-hour estimation as a calibrated model -- after a year of scoping estimates versus actuals, the deltas per scope type would give a real pricing function for seniority mix; most firms throw this data away in invoicing. Both are leadership-system problems, and both are cheap to start with a spreadsheet.

## Proof of concept

`v5-poc/security-team-leadership-poc.py` computes the finding-to-fix funnel with leak attribution per operator: conversion ratios at each stage, the narrow stage named with the attribution the artifact assigns it, and reasonless dismissals called out as the leading indicator of a broken client relationship. On the embedded fixture:

```
$ python security-team-leadership-poc.py
operator_b: proposed=9
    proposed->verified   89%
    verified->accepted   38%
    narrow stage: verified->accepted -- impact framing or client trust issue
    2 reasonless dismissal(s): leading indicator of a broken client relationship

team-wide narrow stage: verified->accepted on operator_b. Staff the middle
of the funnel; hunting is the stage with the most substitutes.
```

The fixture's shape is asserted by `--selftest`: operator_b narrows at verified-to-accepted (framing, not hunting) and a healthy operator passes clean.

## The lab

`v5-lab/security-team-leadership-lab.yml` runs the funnel analyzer in a no-network Python container over the embedded fixture, or over `funnel.json` if you export your tracking board's per-operator counts next to it. The ratios, not the counts, are the coaching material -- the container exists to make that check a Monday habit.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
