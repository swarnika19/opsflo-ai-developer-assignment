"""LLM classification with a rule-based fallback."""
import json
import re

from models import Classification
from prompt import PROMPT

KEYWORDS = {
    "Sensor": ["sensor", "reading", "detector", "gauge", "probe", "calibrat"],
    "Electrical": ["wiring", "wire", "motor", "spark", "short circuit", "power",
                   "voltage", "breaker", "fuse", "burning smell", "electric"],
    "Mechanical": ["belt", "bearing", "gear", "vibrat", "noise", "leak",
                   "shaft", "roller", "jam", "conveyor", "lubricat"],
}
HIGH = ["stopped", "smoke", "fire", "spark", "burning", "overheat", "shock",
        "short circuit", "wiring", "exposed", "not starting"]
MEDIUM = ["noise", "vibrat", "not responding", "not displaying", "leak",
          "slow", "fail", "broken", "jam", "fault", "incorrect"]


def _has(text, word):
    return re.search(r"\b" + re.escape(word), text) is not None


def classify_with_rules(complaint):
    text = complaint.lower()
    scores = {c: sum(_has(text, w) for w in words) for c, words in KEYWORDS.items()}
    best = max(scores, key=scores.get)   # ties go to the first category listed
    category = best if scores[best] else "Unknown"
    if any(_has(text, w) for w in HIGH):
        priority = "High"
    elif any(_has(text, w) for w in MEDIUM):
        priority = "Medium"
    else:
        priority = "Low"
    return Classification(category=category, priority=priority)


def classify(complaint, llm=None):
    """Return (Classification, method)."""
    if llm is not None:
        try:
            reply = llm.invoke(PROMPT.format(complaint=complaint)).content
            data = json.loads(re.search(r"\{.*\}", reply, re.S).group())
            return Classification(**data), "llm"
        except Exception as error:  # network, rate limit or invalid output
            print(f"[warning] LLM failed ({type(error).__name__}); using rules.")
    return classify_with_rules(complaint), "rules"
