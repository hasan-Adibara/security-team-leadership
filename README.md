# Security team leadership: your product is the client's decision quality, not your exploits

I have worked with analysts who could chain Kerberos attacks in their sleep and still ran teams that delivered late, shallow, or both. The lesson took me years to articulate: a pentest team does not fail on technical skill. It fails on handoffs -- scoping to execution, execution to reporting, reporting to the client's remediation loop. Every one of those handoffs is a people problem wearing a process costume.

If you lead an offensive team, your actual product is not exploits; it is the client's decision quality after your report lands, and decisions are made by humans who are tired, political, and measurement-pressured. Everything I do as a lead follows from that definition of the product.

## Engagement staffing is a risk decision, not a calendar problem

The instinct is to staff by availability: whoever is free gets the test. That instinct quietly destroys report quality, because exploitation is the cheap half of the work. Anyone with a good cheatsheet can confirm ESC1 on a misconfigured AD CS certificate template. The expensive half is knowing that the same template, in a telecom with three merged AD forests, is probably reachable from the partner-forest trust you found on day one -- and structuring the test so the client learns the chain, not the node.

I staff engagements in pairs: one operator who hunts, one who writes, and I rotate the roles deliberately. Juniors who only ever hunt become tool operators; juniors who only ever write become out of date. The rotation is a capability investment that costs maybe ten percent of throughput on any single engagement -- cheap insurance against the day your senior operator resigns and takes the institutional memory of your biggest client out the door.

The effect most leads miss: staffing shapes what the client believes about their own risk. If your junior finds the pre-auth RCE but misses the chain into the payment segment, the client fixes the RCE, feels safer, and their mental model of the attack surface is now worse than before you arrived. A test that finds the loud thing and not the connected things actively miscalibrates your customer. That is why I scope senior review into the middle of an engagement, not just the end -- halfway through, I sit with the operator and ask the only question that matters: what have we assumed but not verified?

## The debrief is where the engagement actually pays out

A finding without an accepted story behind it gets deprioritized. A finding the client's own engineer reproduced in front of their manager gets fixed. Where does a team actually break? Not on tooling. The debrief is where that transfer happens, and most teams treat it as a formality.

I run debriefs with a hard rule: no blame for how the finding got in, full attention on why it survived. The language matters: "you left this exposed" ends the conversation; "here is the path an attacker takes from the guest Wi-Fi to your domain admin, and here is the one control that would have broken it" starts a budget conversation. When I demo the chain live -- one terminal, real environment, staged credentials -- the room stops negotiating severity and starts asking how fast they can change things:

```
# debrief demo discipline (30 seconds per hop, rehearsed the day before)
secretsdump.py corp.local/jdoe@10.1.2.3            # hop 1: foothold -> creds
GetUserSPNs.py corp.local/jdoe -request            # hop 2: kerberoast svc
psexec.py corp.local/administrator@10.1.4.5        # hop 3: the point made
```

Structure it in three movements: what we did, what an attacker gains, what we change first. Never more than forty-five minutes, because attention dies after that. And always bring the fix owners into the room. The single most common debrief failure is briefing security leadership while the engineer who owns the box hears about it two weeks later through a ticket queue. The engineer is your ally -- they patched in thirty minutes last time, and that speed is a trust asset: when an incident comes and you tell the CEO "this team remediates in hours, not weeks," you are quoting their track record. Protect that reputation by making their fixes easy to say yes to.

## Two lies the board exposes

We run engagement work through a board like any delivery team: findings as tickets, retests as sprints, client questions as tracked work. That part is unremarkable. What the board actually does for a security team is expose two lies.

First, the lie of "we'll write it up at the end": if the finding is not ticketed the day it is confirmed, it does not exist -- and the report becomes a two-week archaeology project nobody funds. Second, the lie of retest debt: clients accumulate "we'll get to it this quarter" items, and without a visible aging column nobody sees the backlog of confirmed, unmitigated, exploitable issues growing. I make retest aging a standing agenda item in every client check-in. Tickets do not fix anything by themselves; they just make avoidance expensive enough to notice.

Inside the team, I read the board differently than a delivery manager would. A ticket blocked for three days is a mentoring signal -- someone does not know how to articulate what they found, or is afraid their finding is wrong. Both are coachable in fifteen minutes. The board is my early-warning system for confidence problems in juniors, which is the real meaning of mentoring in this job: you are not teaching people to run tools, you are teaching them to trust their own read of a system and defend it in a room full of skeptical engineers. The aging query I run every Monday makes the mirror unavoidable:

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

## QA the report like it is exploit code

We fuzz our payloads but we do not proofread our reports, and the report is the only artifact the client ever sees. My QA bar: every finding has a reproduction another operator could follow without asking a question, an impact statement written in the client's business language, and a remediation the fix owner can act on without a meeting. I keep a private list of the reports that got the best client response and study what they did. The pattern is boring and consistent: fewer findings, deeper stories, each tied to a named owner and a concrete control. A twenty-five-finding report gets skimmed; a seven-finding report with a convincing kill chain gets a budget line. Editing down takes longer than writing, and it is the highest-value hour in the engagement.

The QA checklist is short enough to actually run: does every reproduction work from a clean VM; is every severity arguable from its CVSS vector; does every finding name its fix owner; does the executive brief contain one sentence that could not have been written without the test? A fifth check catches the error I most often see in other teams' reports: is every finding still true at the time of delivery? Environments change during the write-up window, and a finding verified on day two but delivered on day twenty without re-verification is a credibility risk disguised as a report.

## Build the team you will need in three years

Hiring for the current stack gets you a team that ages with the stack. I hire for reconstruction ability: give someone an unfamiliar environment and watch how they build a mental model of it. Tool fluency is trainable in months; the discipline of forming and discarding hypotheses is not. And I protect the mandate explicitly: my team tests the way attackers behave, which means some findings will be embarrassing to whoever configured the thing. The lead's real job is absorbing that political pressure so operators never self-censor in the field. A team that softens findings to keep friends has stopped being a red team and become a rubber stamp with expensive tooling.

One admission from the leadership side, stated honestly: the retention risk in offensive teams is not money -- it is meaning decay. The best operators leave when they conclude their findings change nothing, and that conclusion is produced by the client's inaction plus the lead's silence about it. Tracking remediation outcomes as a first-class team metric, and celebrating the fixes (not the exploits) in team meetings, is the cheapest retention program I know. The side effect is real too: operators who see their work produce change write better reports, because they have met the people who act on them.

Technical brilliance is rentable, but trust is not -- the team's real asset is that the client believes what you tell them, and you spend or earn that belief in every debrief, every report, and every thirty-minute patch cycle.

---

**Hasan Adibara** -- Pentest Team Lead (MTN Irancell), Red Team Operations, Web & Network Penetration Testing. PTES / OWASP / MITRE ATT&CK.
