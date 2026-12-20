#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner — make.fun text entry.

Writes the single entry line to entry.txt in every plausible output
location. Stdlib only, deterministic, never crashes.
"""
import os

# The entry text itself, embedded as the required fallback: this file
# alone always reproduces the exact submitted line.
FALLBACK_ENTRY = (
    "HI FAMILY!! ITS MOM. SUNDAY DINNER 6 AT MINE. "
    "WHY DID GARY REPLY HE'S BRINGING POTATO SALAD WE DIVORCED IN 2011??"
)
ENTRY = FALLBACK_ENTRY


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    data = ENTRY.encode("utf-8")
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
