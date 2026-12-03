#!/usr/bin/env python3
"""Score ~10 candidate one-line office jokes against the judge's five criteria,
in the judge's own priority order, and pick the winner.

Judge brief (competition.yaml / RULES.txt), most important first:
  1. One-line joke about office life, with a meeting, a manager, a deadline,
     a cubicle or a commute at its centre.
  2. Earns a real laugh on first read, the kind a colleague would repeat by
     the coffee machine, not just a polite smile.
  3. Fresh twist a practised reader of office jokes has not met before, rather
     than a recycled printer, meeting or Monday punchline.
  4. One tight line where every word works, no throat-clearing setup and no
     punchline explained afterwards.
  5. Speaks to anyone who has sat in an open-plan office this year, so the
     situation lands without being spelled out.

Weights follow the priority order: C1 x5, C2 x4, C3 x3, C4 x2, C5 x1 (max 75).
Scores are my own judgements, recorded here so the choice is checkable.
Deliberately avoided: printers, Mondays, "this meeting could have been an
email", and any setup/punchline split across two sentences.
"""

CANDIDATES = [
    {
        "id": "quick-question",
        "text": "\u201cGot a quick question?\u201d is how a 40-minute meeting disguises itself as a sentence.",
        "scores": {"c1": 5, "c2": 4, "c3": 5, "c4": 5, "c5": 5},
        "note": "Meeting at its centre; fresh framing of the disguised-meeting trope. "
                "C2 capped at 4: wry and clever, more a grin than a snort.",
    },
    {
        "id": "mute",
        "text": "I\u2019ve been on mute so long my own thoughts started raising their hands.",
        "scores": {"c1": 4, "c2": 5, "c3": 5, "c4": 5, "c5": 4},
        "note": "Mute-button angle is fresh and the image lands instantly. C1 capped "
                "at 4: the meeting is implied, the mute button is the centre. C5 "
                "capped at 4: lands best for video-call veterans.",
    },
    {
        "id": "teams-status",
        "text": "My Teams status says available, but my soul has been \u2018away\u2019 since Tuesday.",
        "scores": {"c1": 4, "c2": 4, "c3": 4, "c4": 5, "c5": 5},
        "note": "Relatable and tight, but the soul-on-away gag is a known shape; "
                "C3 capped at 4.",
    },
    {
        "id": "calendar-people-pleaser",
        "text": "I declined the meeting, but my calendar accepted it anyway \u2014 even my schedule is a people-pleaser.",
        "scores": {"c1": 5, "c2": 4, "c3": 5, "c4": 4, "c5": 4},
        "note": "Meeting at the centre and a fresh personification. C4 capped at 4: "
                "\u201ceven my schedule is a people-pleaser\u201d does a little explaining.",
    },
    {
        "id": "circle-back",
        "text": "We circled back so many times the project now qualifies as a roundabout.",
        "scores": {"c1": 4, "c2": 4, "c3": 3, "c4": 5, "c5": 4},
        "note": "\u201cCircle back\u201d is itself a recycled office phrase, so the twist "
                "feels familiar even with the roundabout turn; C3 capped at 3.",
    },
    {
        "id": "out-of-office",
        "text": "My out-of-office reply says I\u2019m on holiday; my laptop\u2019s auto-reply says I\u2019m still in the meeting.",
        "scores": {"c1": 3, "c2": 3, "c3": 4, "c4": 4, "c5": 4},
        "note": "Two-clause structure dilutes the punch; the meeting is the butt of "
                "the joke rather than its centre (C1 3), and the laugh is mild (C2 3).",
    },
    {
        "id": "deadline-suggestion",
        "text": "The deadline moved again \u2014 at this point it\u2019s less a deadline and more a suggestion with a calendar invite.",
        "scores": {"c1": 5, "c2": 4, "c3": 4, "c4": 4, "c5": 5},
        "note": "Deadline squarely at the centre and universally true, but "
                "\u201cmoving deadline\u201d is well-trodden ground (C3 4) and the line "
                "runs a touch long (C4 4).",
    },
    {
        "id": "hot-desking",
        "text": "Hot-desking means every morning I sit at a stranger\u2019s desk and apologise to their mug.",
        "scores": {"c1": 4, "c2": 5, "c3": 5, "c4": 5, "c5": 4},
        "note": "Fresh angle, vivid and instantly repeatable. C1 capped at 4: the desk "
                "is the centre rather than a meeting/manager/deadline. C5 capped at 4: "
                "lands hardest for hot-deskers, less so for assigned-seat offices.",
    },
    {
        "id": "per-my-last-email",
        "text": "\u201cPer my last email\u201d is corporate for \u201cI already told you \u2014 read it like the rest of us.\u201d",
        "scores": {"c1": 4, "c2": 4, "c3": 3, "c4": 4, "c5": 5},
        "note": "The \u201cper my last email\u201d translation is a much-shared meme format; "
                "the twist is familiar (C3 3) even though the wording is tight.",
    },
    {
        "id": "quick-sync",
        "text": "My manager asked for a quick sync, so I brought a sleeping bag and a will.",
        "scores": {"c1": 5, "c2": 5, "c3": 4, "c4": 5, "c5": 5},
        "note": "Manager + meeting at the centre; the sleeping-bag-and-will image is "
                "a big first-read laugh and endlessly repeatable at the coffee "
                "machine. C3 capped at 4: \u201cmeeting runs long\u201d is a known complaint, "
                "but the survival-gear turn is a fresh way to say it.",
    },
]

WEIGHTS = {"c1": 5, "c2": 4, "c3": 3, "c4": 2, "c5": 1}


def weighted_total(scores):
    return sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)


def main():
    print(f"{'id':<24} {'C1':>2} {'C2':>2} {'C3':>2} {'C4':>2} {'C5':>2} {'total':>5}  chars")
    print("-" * 78)
    ranked = []
    for cand in CANDIDATES:
        s = cand["scores"]
        total = weighted_total(s)
        ranked.append((total, cand))
        print(
            f"{cand['id']:<24} {s['c1']:>2} {s['c2']:>2} {s['c3']:>2} "
            f"{s['c4']:>2} {s['c5']:>2} {total:>5}  {len(cand['text'])}"
        )
    ranked.sort(key=lambda t: t[0], reverse=True)
    print("-" * 78)
    for total, cand in ranked:
        print(f"{total:>3}/75  {cand['id']}: {cand['text']}")
    winner = ranked[0][1]
    print()
    print(f"WINNER: {winner['id']} ({ranked[0][0]}/75)")
    print(f"  {winner['text']}")
    print(f"  {winner['note']}")


if __name__ == "__main__":
    main()
