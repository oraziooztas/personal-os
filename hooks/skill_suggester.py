#!/usr/bin/env python3
"""Prompt-submit hook: suggest a relevant skill, conservatively.

Sanitized example. Reads a JSON index of skills, scores the incoming prompt against
each skill's trigger words, and prints one hint only when the best match clears a
confidence threshold. Stays silent otherwise, by design.

Index format (skills_index.json):
    [
      {"name": "second-brain-link",
       "triggers": ["link", "article", "video", "notes", "cross-reference"]},
      ...
    ]
"""

import json
import re
import sys
from pathlib import Path

INDEX_PATH = Path(__file__).parent / "skills_index.json"
THRESHOLD = 0.40  # tuned so it fires roughly once every several prompts


def tokenize(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]{3,}", text.lower())}


def score(prompt_tokens: set[str], triggers: list[str]) -> float:
    trig = {t.lower() for t in triggers}
    if not trig:
        return 0.0
    hits = sum(1 for t in trig if t in prompt_tokens)
    return hits / len(trig)


def main() -> None:
    # Fail open: a hook must never block the user.
    try:
        prompt = sys.stdin.read().strip()
        if not prompt or prompt.startswith("/"):
            return  # explicit slash-commands need no suggestion
        if not INDEX_PATH.exists():
            return
        skills = json.loads(INDEX_PATH.read_text())
        tokens = tokenize(prompt)
        best = max(
            (score(tokens, s.get("triggers", [])), s["name"]) for s in skills
        ) if skills else (0.0, "")
        if best[0] >= THRESHOLD:
            print(f"hint: this looks like a job for `/{best[1]}`")
    except Exception:
        return  # silent on any failure


if __name__ == "__main__":
    main()
