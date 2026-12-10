# Security team leadership: your product is the client's decision quality, not your exploits

I have worked with analysts who could chain Kerberos attacks in their sleep and still ran teams that delivered late, shallow, or both. The lesson took me years to articulate: a pentest team does not fail on technical skill. It fails on handoffs -- scoping to execution, execution to reporting, reporting to the client's remediation loop. Every one of those handoffs is a people problem wearing a process costume.

If you lead an offensive team, your actual product is not exploits; it is the client's decision quality after your report lands, and decisions are made by humans who are tired, political, and measurement-pressured. Everything I do as a lead follows from that definition of the product.

## Engagement staffing is a risk decision, not a calendar problem

The instinct is to staff by availability: whoever is free gets the test. That instinct quietly destroys report quality, because exploitation is the cheap half of the work. Anyone with a good cheatsheet can confirm ESC1 on a misconfigured AD CS template. The expensive half is knowing that the same template, in a telecom with three merged AD forests, is probably reachable from the partner-forest trust you found on day one -- and structuring the test so the client learns the chain, not the node.

I staff engagements in pairs: one operator who hunts, one who writes, and I rotate the roles deliberately. Juniors who only ever hunt become tool operators; juniors who only ever write become out of date. The rotation is a capability investment that costs maybe ten percent of throughput on any single engagement -- cheap insurance against the day your senior operator resigns and takes the institutional memory of your biggest client with them.

The effect most leads miss: staffing shapes what the client believes about their own risk. If your junior finds the pre-auth RCE but misses the chain into the payment segment, the client fixes the RCE, feels safer, and their mental model of the attack surface is now worse than before you arrived. A test that finds the loud thing and not the connected things actively miscalibrates your customer. That is why I scope senior review into the middle of an engagement, not just the end -- halfway through, I sit with the operator and ask: what have we assumed but not verified?

## The finding-to-fix funnel: a mental model for where the team leaks value

The frame I use to organize everything a pentest team does is **the finding-to-fix funnel**: every engagement produces raw discoveries, and value leaks at each stage between discovery and the client's actual change -- so a lead's job is to instrument the funnel and staff the stages, not just the hunting. The stages and their leak rates, from my own archive: discovery-to-confirmation leaks when an operator cannot articulate why a finding matters (the bug is real and dies in the daily standup, unraised); confirmation-to-report leaks during the write-up window (findings rot, environments change, the draft sits); report-to-debrief leaks when the fix owner is not in the room; and debrief-to-fix leaks on ownership ambiguity -- "who fixes this" disputes kill more remediations than technical disagreements ever have. The payoff is resource allocation: most leads staff the top of the funnel heavily (skilled hunters) and starve the middle, which is backwards, because hunting is the stage with the most substitutes (tools, methodology, a second operator) and the reporting stage has none. When I diagnose a struggling team, I map their last three engagements onto the funnel and look for the narrow stage -- it is almost never the hunting. The model also reframes the classic lead error, the hero operator: a hunter who finds ten flaws and articulates none of them leaks at stage one, while a moderate hunter who writes like a consultant delivers fixes. The team you need is balanced across the funnel, and rotation between hunting and writing is how you build that balance instead of hiring for it and hoping.

## The debrief is where the engagement actually pays out

A finding without an accepted story behind it gets deprioritized. A finding the client's own engineer reproduced in front of their manager gets fixed. Where does a team actually break? Not on tooling -- the debrief is where that transfer happens, and most teams treat it as a formality.
I run debriefs with a hard rule: no blame for how the finding got in, full attention on why it survived. The language matters: "you left this exposed" ends the conversation; "here is the path an attacker takes from the guest Wi-Fi to your domain admin, and here is the one control that would have broken it" starts a budget conversation. When I demo the chain live -- one terminal, real environment, staged credentials -- the room stops negotiating severity and starts asking how fast they can change things:

```
# debrief demo discipline (30 seconds per hop, rehearsed the day before)
secretsdump.py corp.local/jdoe@10.1.2.3            # hop 1: foothold -> creds
GetUserSPNs.py corp.local/jdoe -request            # hop 2: kerberoast svc
psexec.py corp.local/administrator@10.1.4.5        # hop 3: the point made
```

Structure it in three movements: what we did, what an attacker gains, what we change first. Never more than forty-five minutes, because attention dies after that. And always bring the fix owners into the room. The most common debrief failure is briefing security leadership while the engineer who owns the box hears about it two weeks later through a ticket queue. The engineer is your ally -- they patched in thirty minutes last time, and that speed is a trust asset: when an incident comes and you tell the CEO "this team remediates in hours, not weeks," you are quoting their track record. Protect it by making their fixes easy to say yes to.

## The operator's decision path: leading through the forks nobody documents

Leading an offensive team is a sequence of forks, and the tempting options are reliably wrong. **Fork one: the strongest technical person asks to lead.** The tempting move is to promote them -- expertise should compound, and the title is the obvious recognition. Wrong turn, and the mechanism is worth spelling out: the skills that make a great operator (depth-first obsession, low need for closure, tolerance for rabbit holes) are nearly the inverse of what delivery leadership needs (breadth, interruption tolerance, saying no to interesting work); promoting your best hunter typically costs you a great hunter and gains you a mediocre lead, and the hunter often leaves within a year. The right move is a technical-track role with equivalent standing and pay. **Fork two: a client asks you to soften a finding.** The tempting move is to accommodate -- the relationship pays the bills, the finding is arguable, one adjective will not hurt. Wrong turn: the first softened sentence sets the exchange rate, and operators who learn their work gets edited for comfort start self-censoring in the field, a capability loss no revenue recovers. The right move is to hold the vector (the CVSS vector is the neutral artifact) and offer the environmental-modifier process instead. **Fork three: an engagement's window is half gone and the operator has one finding.** The tempting move is to extend or escalate pressure on the operator. Wrong turn: low yield at mid-engagement is usually a scoping or environment problem, not an effort problem, and pressure produces noise findings that burn the credibility the report needs. The right move is the mid-engagement review -- "what have we assumed but not verified" -- because the honest answer in a low-yield engagement is almost always a pivot: the testable surface is elsewhere, and the lead's job is to move the hours, not to squeeze the operator.

## Two lies the board exposes

We run engagement work through a board like any delivery team: findings as tickets, retests as sprints, client questions as tracked work. What the board actually does for a security team is expose two lies.

First, the lie of "we'll write it up at the end": if the finding is not ticketed the day it is confirmed, it does not exist -- and the report becomes a two-week archaeology project nobody funds. Second, the lie of retest debt: clients accumulate "we'll get to it this quarter" items, and without a visible aging column nobody sees the backlog of confirmed, unmitigated, exploitable issues growing. I make retest aging a standing agenda item in every client check-in. Tickets do not fix anything by themselves; they make avoidance expensive enough to notice.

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

Some honest numbers bound the leadership decisions. A senior operator's effective testing throughput on a mid-size engagement is roughly four to five productive hours a day once meetings, write-ups, and context switches are counted -- a two-week engagement is about fifty operator-hours, and every hour of interruption (the "quick question" client call, the meeting invited by default) comes out of exploitation depth, not slack. That arithmetic is the real argument for the operator-writer pair: the writer absorbs the documentation load, so the hunting hours stay intact. The same math prices senior review: my mid-engagement review costs one to two hours and redirects the test's remaining fifty percent often enough that it is the highest-yield hours I spend. Retention math belongs here too: replacing a senior operator costs six to nine months of effective capacity once recruiting, ramp-up, and client re-trust are counted -- so the cheap interventions (rotation, visible remediation outcomes, public credit) should be evaluated against a six-month vacancy, not against zero, because that is the number they compete with.

## QA the report like it is exploit code

We fuzz our payloads but we do not proofread our reports, and the report is the only artifact the client ever sees. My QA bar: every finding has a reproduction another operator could follow without asking a question, an impact statement written in the client's business language, and a remediation the fix owner can act on without a meeting. The pattern in the reports that got the best client response is boring and consistent: fewer findings, deeper stories, each tied to a named owner and a concrete control. A twenty-five-finding report gets skimmed; a seven-finding report with a convincing kill chain gets a budget line.

The QA checklist is short enough to actually run: does every reproduction work from a clean VM; is every severity arguable from its CVSS vector; does every finding name its fix owner; does the executive brief contain one sentence that could not have been written without the test? A fifth check catches the error I most often see in other teams' reports: is every finding still true at delivery? A finding verified on day two but delivered on day twenty without re-verification is a credibility risk disguised as a report.

## Where teams fail, and how the lead notices in time

Team failure announces itself in leading indicators, and the recovery windows are short. **The board shows a ticket blocked for days on a junior's engagement.** Wrong recovery: unblock it yourself -- fast, but it teaches the junior that the lead is the escalation path, and the block was the lesson. Right recovery: fifteen minutes of questioning until they either articulate the finding or discover it is wrong; both outcomes are wins. **A senior operator's findings stop appearing in client fixes.** You notice in the remediation tracking, months later. Wrong recovery: push the client harder. Right recovery: look at the funnel -- the operator may be finding real things and failing to narrate them; the fix is pairing, not pressure. **The debrief room is quiet -- no questions, no pushback.** Wrong recovery: declare it a success because nobody objected. Right recovery: treat silence as a delivery failure -- a room that asks nothing understood nothing, and the fix is the live demo plus the fix owners present, because pushback is the sound of engagement. **Your best operator gives notice.** Wrong recovery: counteroffer and hope. Right recovery: the rotation system you should have been running is the mitigation -- if the institutional memory of your biggest client lives in one head, the loss was scheduled the day you stopped rotating. **A report ships and a finding fails the client's validation.** Wrong recovery: quietly correct the finding and apologize. Right recovery: correct it loudly, re-verify every sibling finding from the same engagement, and tell the client what changed in your QA -- one failed validation handled well is recoverable; a pattern ends the relationship, and the pattern starts the first time the correction is quiet. The meta-signal: team failures surface in artifacts (boards, reports, rooms) long before anyone says anything, and a weekly hour of reading them with suspicion is the cheapest early-warning system the job offers.

## Build the team you will need in three years

Hiring for the current stack gets you a team that ages with the stack. I hire for reconstruction ability: give someone an unfamiliar environment and watch how they build a mental model of it. Tool fluency is trainable in months; the discipline of forming and discarding hypotheses is not. And I protect the mandate explicitly: my team tests the way attackers behave, which means some findings will be embarrassing to whoever configured the thing. The lead's real job is absorbing that political pressure so operators never self-censor in the field.

One admission from the leadership side, stated honestly: the retention risk in offensive teams is not money -- it is meaning decay. The best operators leave when they conclude their findings change nothing, and that conclusion is produced by the client's inaction plus the lead's silence about it. Tracking remediation outcomes as a first-class team metric, and celebrating the fixes (not the exploits) in team meetings, is the cheapest retention program I know; operators who see their work produce change write better reports, because they have met the people who act on them.

Technical brilliance is rentable, but trust is not -- the team's real asset is that the client believes what you tell them, and you spend or earn that belief in every debrief, every report, and every patch cycle.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
