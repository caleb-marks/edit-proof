"""Questions for a side-by-side review. Cues alone are not verdicts."""

import re

ROLES = (
    "Read each version independently. Map actor, action, affected party, object, conditions, "
    "time, quantity and certainty. Compare those assignments in both directions. "
    "Find a concrete situation where one version would be true and the other false, or "
    "someone would have a different duty. If one exists, mark changed. "
    "Reordering or rephrasing the same assignments preserves meaning."
)
CHECKS = (
    (
        r"[$€£]|\b(fee|pay\w*|charg\w*|cost\w*|free|exempt\w*|except\w*|unless|waiv\w*)\b",
        "Who pays or qualifies, who is excluded, and under which condition?",
    ),
    (
        r"\b(from|until|was|now|previous\w*|instead|moved?|shift\w*|before|after|by|earli\w*|later|deadline)\b",
        "Which value is old, which is current, and is the cutoff inclusive?",
    ),
    (
        r"\d|\b(most|least|maximum|minimum|all|only|every|more|fewer|less)\b",
        "Which group or unit does each figure describe? Check limits, direction and denominator.",
    ),
    (
        r"\b(may|might|will|would|could|can|must|should|plan\w*|expect\w*|likely|confirm\w*|propos\w*|estimate\w*|about|intend\w*)\b",
        "Is each action possible, planned, binding or already done?",
    ),
    (
        r"\b(to|for|by|with|from|told|said|owes?|sent|gave|asked|received|responsible)\b",
        "Who initiated the action and who receives it? Check active and passive wording.",
    ),
)


def questions(before, after):
    text = before + "\n" + after
    return [q for pattern, q in CHECKS if re.search(pattern, text, re.I)]


def guidance(before, after):
    return "\n".join([ROLES, *questions(before, after)])
