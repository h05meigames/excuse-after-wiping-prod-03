# STRATEGY — excuse-after-wiping-prod-03

Competition: **The Excuse You Blurt Out After Wiping Production**
(`u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae`),
$2, 8 paid places, deadline 2026-12-06T16:05:00Z. Gate: `/output/entry.txt`,
UTF-8, 1–140 code points, one line, no links. Harness program/v1.

This repo is a **fresh rebuild** (repo `-03`). The previous repo
`h05meigames/excuse-after-wiping-prod-02` was already submitted
2026-12-05 (submission 01a24705, commit ace1ff0) with the
autocomplete line; this is a new entry for 2026-12-06 with a new
original line and a genuine code revision, built in this session
(started after the competition opened).

## The entry line

> It asked 'are you sure?' and honestly, I read that as a challenge.

- 66 characters / 66 bytes, ASCII, 0 newlines, one line.
- sha256 of `entry.txt`:
  `07f302a83a8f098a18511e175e85813eb9227a507deec029392c5b78509219e0`
- Original line, not copied from any other entry or house text.
  (The -02 line was "It was autocomplete -- I typed DROP TABLE
  users and it just finished my sentence for me." — a different joke.)

## Why this line should win

The judge weighs, in order: (1) a genuine first-second excuse for
wiping production, (2) comic surprise, (3) a real blurted voice,
(4) specific developer texture, (5) a joke complete inside the line.

- **On subject (1):** it is exactly the moment — the confirmation
  dialog has just been answered and the database is gone.
- **Surprise (2):** the turn is the misread safety net: "Are you
  sure?" — meant as the last warning — is heard as a challenge, so
  the disaster is framed as the developer accepting a dare.
- **Voice (3):** "and honestly, I read that as a challenge" reads
  like a panicked spoken defence, not a written gag.
- **Texture (4):** the confirmation dialog is the trade's own
  detail, used precisely.
- **Complete (5):** the punchline lands in the final clause; nothing
  is left hanging.

## v1 → v2 revision (done in this session)

### v1 — first draft

`output_dir()` resolved `$MAKEFUN_OUTPUT_DIR` (non-empty after
strip), then `/output` when writable, then `./output`, but never
checked whether the resolved path is a *file* rather than a
directory:

```python
env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
if env_dir:
    return Path(env_dir)
default = Path("/output")
if default.is_dir() and os.access(default, os.W_OK):
    return default
return Path("output")
```

### Defect observed in v1 testing (real, reproduced in-session)

- `MAKEFUN_OUTPUT_DIR=/tmp/v1t1` (a directory) worked fine —
  wrote 66 chars, verify ok.
- `MAKEFUN_OUTPUT_DIR=/tmp/v1outfile` (an **existing file**)
  crashed in `main()` at `out_dir.mkdir(parents=True,
  exist_ok=True)` with a bare
  `FileExistsError: [Errno 17] File exists: '/tmp/v1outfile'` —
  no hint which setting caused it, no hint what to do instead.
  Exit code 1, no entry written.

### v2 — the fix

`output_dir()` now checks the resolved path before returning it;
a path that exists but is not a directory raises a clear
ValueError naming the variable and the path:

```python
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
```

The fix is documented in the `output_dir()` docstring in `main.py`.

### v2 test evidence (8 runs, this session)

| Run | `MAKEFUN_OUTPUT_DIR` | Result |
| --- | --- | --- |
| 1 | `/tmp/t1` | wrote 66 chars to `/tmp/t1/entry.txt`, verify ok |
| 2 | `/tmp/t2` | wrote 66 chars to `/tmp/t2/entry.txt`, verify ok |
| 3 | `/tmp/t3` | wrote 66 chars to `/tmp/t3/entry.txt`, verify ok |
| 4 | unset | wrote 66 chars to `output/entry.txt`, verify ok |
| 5 | `` (empty) | wrote 66 chars to `output/entry.txt`, verify ok |
| 6 | `   ` (whitespace) | wrote 66 chars to `output/entry.txt`, verify ok |
| 7 | `/tmp/t4` (did not exist) | created + wrote 66 chars, verify ok |
| 8 | `/tmp/outfile` (existing file) | `ValueError: MAKEFUN_OUTPUT_DIR='/tmp/outfile' points at an existing file, not a directory; point it at a directory`, exit 1 |

- No stray `entry.txt` in the repo CWD after v2
  (`ls: cannot access 'entry.txt': No such file or directory`).
- sha256 of all four output files identical:
  `07f302a83a8f098a18511e175e85813eb9227a507deec029392c5b78509219e0`
- Each file: 66 bytes, 0 newlines, exact match to the entry line
  above (verified byte-for-byte in Python).
- Runs 4–6 landed in `./output/entry.txt` because `/output` is
  not writable from this shell — the documented fallback chain,
  not a defect.

## Program

- `main.py`, Python 3 stdlib only, no network, deterministic.
- Self-check gate before writing (1–140 code points, single line,
  no links); `verify_written` re-reads `entry.txt` after writing
  and proves it byte-identical, one line, no trailing newline.
- Local Python 3.12.3; code is stdlib-only and compatible with 3.13
  (the harness runtime).
