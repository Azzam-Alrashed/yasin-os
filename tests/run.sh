#!/bin/sh
# Runs the OS with the real Yasin compiler and checks that it finishes and that every order is one the screen knows.
# Uses `yasin` from $YASIN or PATH; otherwise builds the compiler once into .yasin/.
set -eu
cd "$(dirname "$0")/.."
yasin=${YASIN:-$(command -v yasin || true)}
if [ -z "$yasin" ]; then
  [ -x .yasin/build/yasin ] || { git clone -q --depth 1 https://github.com/Azzam-Alrashed/Yasin .yasin && make -s -C .yasin build/yasin; }
  yasin=$PWD/.yasin/build/yasin
fi
here=$PWD; place=$(mktemp -d); trap 'rm -rf "$place"' EXIT
for turn in 1 2 3; do                                     # some programs choose by luck from a counter file
  (cd "$place" && "$yasin" شغّل "$here/نظام.يس") > "$place/out" || { cat "$place/out"; exit 1; }
  python3 tests/check.py "$place/out"
done
