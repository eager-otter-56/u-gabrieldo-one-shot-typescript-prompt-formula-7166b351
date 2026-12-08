#!/usr/bin/env python3
"""Writes the One-Shot TypeScript Prompt Formula entry to entry.txt.

Gate: UTF-8 text, 1-1000 characters, not only whitespace (checked in-program).
"""
import os
import stat
from pathlib import Path

ENTRY = (
    "Act as a staff TypeScript engineer shipping [MODULE] for [USER] on [STACK]. "
    "Contract: [INPUT TYPE] -> [OUTPUT TYPE]; errors: [ERROR UNION]. "
    "Non-negotiables: tsconfig strict:true with noUncheckedIndexedAccess, "
    "exactOptionalPropertyTypes, noImplicitOverride; zero any, as casts, "
    "@ts-ignore or non-null !. "
    "Return Result<T,E> (neverthrow style), never throw across modules; "
    "convert unknown catches with instanceof to typed E, handle every code. "
    "Switches on discriminated unions are exhaustive, ending in assertNever(x). "
    "Parse untrusted input with zod at the boundary; infer types from schemas. "
    "Write vitest tests first: happy, empty/boundary, each error code; mock only I/O. "
    "Verification loop, repeat until green: tsc --noEmit, eslint . --max-warnings 0, "
    "vitest run --coverage, npm run build; fix root causes, never weaken a check. "
    "Ship only with proof: paste all four green outputs, coverage, file list. "
    "Reuse: swap bracketed slots; for CLI/API/UI variants keep gates, change only contract."
)


def main() -> None:
    # Gate asserts: 1-1000 characters, not only whitespace, UTF-8 encodable.
    assert 1 <= len(ENTRY) <= 1000, f"entry length out of gate: {len(ENTRY)}"
    assert ENTRY.strip(), "entry is only whitespace"
    ENTRY.encode("utf-8")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)

    # Read-back verification.
    back = out_path.read_text(encoding="utf-8")
    assert back == ENTRY, "read-back mismatch"
    assert 1 <= len(back) <= 1000 and back.strip()
    mode = stat.S_IMODE(out_path.stat().st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)}"
    print(f"wrote {out_path} ({len(back)} chars, mode {oct(mode)})")


if __name__ == "__main__":
    main()
