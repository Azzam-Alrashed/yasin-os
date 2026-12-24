# Yasin OS

An operating system simulation with a desktop, written in the Yasin language. It prints drawing orders that a screen paints.

## Commands
- Check everything (run before saying done): `mise run check` (uses `yasin` from `$YASIN` or PATH, or builds it into `.yasin/`)

## Gotchas
- A procedure (`إذا قيل`) is one sentence: no loops or conditions inside. Conditions go in definitions, loops in `نظام.يس`.
- Each file must name every file whose definitions it uses; names are unique across the whole program.
- Keep the area x 578–838, y 103–547 free: the stream shows an advert and a webcam there. `tests/check.py` checks it.
- Every change to the drawing orders must be made in `tests/check.py` and in azzam-stream's `retro/js/graphics.js`.
