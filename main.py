"""One-Shot TypeScript Prompt Formula v3 — entry generator.

Writes a single reusable prompt formula (plain text, UTF-8) to
/output/entry.txt. Standard library only, no network, deterministic:
the same bytes are written on every run.

v3 evolves v2: same five-section structure, role line, placeholders
and variants kept; the generic wording is tightened and two named
additions land — one concrete worked example (expense tracker) and
one measurable coverage constraint (>=90% branch coverage).
"""

import hashlib
import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] in one pass: "
    "[FEATURES]. Ship production code, not a sketch. "
    "Example: [APP]=expense tracker, [FEATURES]=add/edit/delete "
    "expense, monthly total; expect src/ + tests, every feature "
    "runnable. "
    "1) STRICT TYPING: strict on; no any, no as, no non-null "
    "assertions, no @ts-ignore/@ts-expect-error/@ts-nocheck; model "
    "unknowns with discriminated unions + exhaustive switches. "
    "2) ERRORS: handle every failure with typed errors or Result; "
    "never swallow errors or catch broadly. "
    "3) TESTS: cover happy path, boundaries, invalid input, every "
    "failure branch; failing test first per bug; \u226590% branch "
    "coverage, every catch branch tested. "
    "4) GATE (non-negotiable): tsc --noEmit, npm run build, eslint, "
    "npm test \u2014 all four pass, zero warnings. "
    "5) VERIFY: run the gate, fix each failure, rerun until green; "
    "paste green build, test, lint output as proof. Shipped only "
    "with that proof. "
    "Variants: [MINIMAL] smallest safe diff; [LIB] exportable module "
    "+ public API docs."
)

OUTPUT_PATH = "/output/entry.txt"


def formula_text() -> str:
    """Return the one-shot TypeScript prompt formula text."""
    return FORMULA


def validate_formula(text: str) -> None:
    """Raise ValueError unless the formula fits the 1-1000 char window."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"formula length out of range: {len(text)}")


def write_entry(path: str, text: str) -> str:
    """Write text as UTF-8 to path and return its SHA-256 hex digest."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    text = formula_text()
    try:
        validate_formula(text)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    digest = write_entry(OUTPUT_PATH, text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
