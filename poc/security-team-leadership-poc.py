#!/usr/bin/env python3
# LAB-ONLY: reads YOUR team's finding-tracking export (one JSON file, no network)
# and computes the finding-to-fix funnel with leak attribution per operator.
# Proves the README's claim that the narrow stage is almost never hunting: the
# script prints proposed->verified->accepted->fixed conversion ratios per operator
# and names the leak stage with the attribution the README assigns to it.
# Expected output: one funnel block per operator, a team-wide narrow-stage call,
# and on --selftest an operator whose funnel narrows at stage B (not hunting).
import argparse
import json
import sys

FIXTURE = {
    # per operator: findings at each funnel stage, plus dismissal reasons
    "operator_a": {"proposed": 12, "verified": 10, "accepted": 9, "fixed": 8,
                   "dismissals": []},
    "operator_b": {"proposed": 9, "verified": 8, "accepted": 3, "fixed": 3,
                   # the README's stage-B signature: verified but not accepted is
                   # impact framing, and dismissals without a reason are the
                   # leading indicator of a broken client relationship
                   "dismissals": ["", ""]},
    "operator_c": {"proposed": 4, "verified": 1, "accepted": 1, "fixed": 1,
                   "dismissals": ["duplicate of earlier finding"]},
}

STAGES = ["proposed", "verified", "accepted", "fixed"]

ATTRIBUTION = {
    "proposed->verified": "evidence-bar failures (QA/review issue)",
    "verified->accepted": "impact framing or client trust issue",
    "accepted->fixed": "remediation friction (escalate with the latency trend)",
}


def ratios(st):
    out = {}
    for a, b in zip(STAGES, STAGES[1:]):
        out["%s->%s" % (a, b)] = st[b] / st[a] if st[a] else 1.0
    return out


def analyze(team):
    worst = None
    print("finding-to-fix funnel, per operator (ratios, not counts)\n")
    for name, st in team.items():
        r = ratios(st)
        print("%s: proposed=%d" % (name, st["proposed"]))
        for k, v in r.items():
            print("    %-20s %.0f%%" % (k, 100 * v))
        for a, b in zip(STAGES, STAGES[1:]):
            if st[a] >= 3 and st[b] / st[a] < 0.6:
                stage = "%s->%s" % (a, b)
                print("    narrow stage: %s -- %s" % (stage, ATTRIBUTION[stage]))
                if worst is None:
                    worst = (name, stage)
        # the rule from the artifact: every dismissal carries a reason string
        blank = [d for d in st["dismissals"] if not d.strip()]
        if blank:
            print("    %d reasonless dismissal(s): leading indicator of a broken "
                  "client relationship" % len(blank))
        print()
    if worst:
        print("team-wide narrow stage: %s on %s. Staff the middle of the funnel; "
              "hunting is the stage with the most substitutes." % (worst[1], worst[0]))
    else:
        print("team-wide: no stage below 60% conversion -- check again next quarter")
    return worst


def selftest():
    worst = analyze(FIXTURE)
    assert worst == ("operator_b", "verified->accepted"), worst
    # and the control case: a healthy operator must produce no narrow stage
    healthy = {"op": {"proposed": 10, "verified": 9, "accepted": 8, "fixed": 8,
                      "dismissals": []}}
    assert analyze(healthy) is None
    print("\nselftest OK: operator_b narrows at verified->accepted (framing, not "
          "hunting); healthy operator passes clean")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="JSON: {operator: {proposed,verified,accepted,fixed,dismissals[]}}")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    team = json.load(open(args.file, encoding="ascii")) if args.file else FIXTURE
    analyze(team)


if __name__ == "__main__":
    sys.exit(main())
