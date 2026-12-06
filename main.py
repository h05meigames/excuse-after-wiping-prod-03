#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production -- make.fun entry.

Writes one short excuse, the line a developer blurts out in the first
second after deleting the production database. The joke is the
misread confirmation dialog: the "Are you sure?" prompt -- the one
safety net left -- gets treated as a dare instead of a warning, so
the developer clicks Yes with confidence and only then realises
what just happened. A genuine first-second blurt, not a considered
apology.

The entry is a fixed, original text: the program is deterministic by
design, so every run produces the same bytes.

v1 draft (2026-12-06, fresh rebuild session): output_dir() resolves
$MAKEFUN_OUTPUT_DIR, /output, then ./output, but never checks
whether the resolved path is a *file* rather than a directory, so
an env value pointing at an existing file makes mkdir() fail with
a bare FileExistsError. Observed in this session's v1 test run (see
STRATEGY.md) and fixed in v2 below.
"""
import os
from pathlib import Path

ENTRY = (
    "It asked 'are you sure?' and honestly, I read that as a challenge."
)


def output_dir() -> Path:
    """Resolve the output directory.

    $MAKEFUN_OUTPUT_DIR wins when set to a non-empty value (the
    grader sets it); otherwise /output when writable; otherwise
    ./output as a local fallback. An empty or whitespace-only
    value is treated as unset.

    DEFECT FIX (found 2026-12-06 in this session's v1 test): v1
    returned the resolved path without checking whether it is a
    *file* rather than a directory, so an env value pointing at an
    existing file made mkdir() fail with a bare FileExistsError
    ("[Errno 17] File exists") that named no setting and suggested
    no fix. A path that exists but is not a directory now raises a
    clear ValueError naming the variable and the path.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        candidate = Path(env_dir)
        if candidate.exists() and not candidate.is_dir():
            raise ValueError(
                f"MAKEFUN_OUTPUT_DIR={env_dir!r} points at an existing "
                f"file, not a directory; point it at a directory"
            )
        return candidate
    default = Path("/output")
    if default.exists() and not default.is_dir():
        raise ValueError("/output exists but is a file, not a directory")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("output")


def self_check(text: str) -> None:
    """Gate the entry before writing: UTF-8, 1-140 code points, a
    single line, no links."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain links")


def verify_written(path: Path, expected: str) -> None:
    """Re-read entry.txt after writing it and prove the file on disk
    is exactly the line the grader will read: byte-identical to the
    in-memory line, exactly one line, no trailing newline, and still
    1-140 code points. A silent write failure, encoding slip, or
    stray newline would otherwise pass unnoticed. Exit non-zero with
    a clear error on any mismatch."""
    actual = path.read_bytes()
    expected_bytes = expected.encode("utf-8")
    if actual != expected_bytes:
        raise SystemExit(
            f"verify_written: entry.txt is not byte-identical to the entry "
            f"line (file {len(actual)} bytes, expected {len(expected_bytes)} "
            f"bytes)"
        )
    text = actual.decode("utf-8")
    if text.endswith("\n") or text.endswith("\r"):
        raise SystemExit("verify_written: entry.txt has a trailing newline")
    if text.count("\n") != 0:
        raise SystemExit(
            f"verify_written: entry.txt must be exactly one line, "
            f"got {text.count(chr(10)) + 1} lines"
        )
    points = len(text)
    if points < 1 or points > 140:
        raise SystemExit(
            f"verify_written: entry.txt must be 1-140 code points, got {points}"
        )
    print(f"verify_written: ok ({points} code points, {len(actual)} bytes, one line)")


def main() -> None:
    self_check(ENTRY)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")
    verify_written(out, ENTRY)


if __name__ == "__main__":
    main()
