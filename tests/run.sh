#!/bin/sh
# Runs the OS with the real Yasin compiler and checks that it finishes and that every order is one the screen knows.
# Uses `yasin` from $YASIN or PATH; otherwise builds the compiler once into .yasin/.
set -eu
cd "$(dirname "$0")/.."
yasin=${YASIN:-$(command -v yasin || true)}
if [ -z "$yasin" ]; then
  version=8bba76eec04d68c2631c25faf3d1607e16f55125       # the compiler this OS was written with
  [ -d .yasin/.git ] || git init -q .yasin
  git -C .yasin fetch -q --depth 1 https://github.com/Azzam-Alrashed/Yasin "$version"
  git -C .yasin checkout -q "$version"
  make -s -C .yasin build/yasin
  yasin=$PWD/.yasin/build/yasin
fi
here=$PWD; place=$(mktemp -d); trap 'rm -rf "$place"' EXIT
for turn in 1 2 damaged; do                                    # some programs choose by luck from a counter file
  if [ "$turn" = damaged ]; then for file in معارك ثعابين خلفية فكرة; do printf '\377\376' > "$place/$file.txt"; done; fi
  for program in نظام لعب تجربة; do
    (cd "$place" && "$yasin" شغّل "$here/$program.يس") > "$place/out" || { cat "$place/out"; exit 1; }
    python3 tests/check.py "$place/out"
  done
done
