#!/usr/bin/env python3
"""Write the one-shot TypeScript prompt formula: a reusable prompt text for an
AI coding agent to produce a clean, bug-free TypeScript app in a single run."""
import os

FORMULA = "Build [APP]: [FEATURE] in TypeScript (strict, ESM, Node 20+). RULES: no `any`, no `as` casts, no `// @ts-ignore`, no `!` — model every failure as a Result/union type; validate all inputs at the boundary (zod); handle every error path explicitly, never swallow errors. STRUCTURE: [MODULES] with one responsibility each; pure functions where possible; no dead code. TESTS: unit tests for every public function (vitest), one happy path + edge cases per function; all tests must pass. VERIFY LOOP: run `npm run build && npm run lint && npm run test` after every change; if anything fails, fix the cause (never weaken the check) and rerun until all three pass; then re-read the diff and remove anything unused. DELIVER: working code only, no placeholders, no TODOs."

# The entry is the formula text itself, written exactly, with no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
