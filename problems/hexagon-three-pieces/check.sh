#!/bin/sh
set -eu
cd "$(dirname "$0")"
root="$PWD"
cd ../f3-forest-edge-indifference
compiler=$(lake env which lean)
libraries=$(lake env printenv LEAN_PATH)
cd "$root"
out="$root/.lake/checked"
mkdir -p "$out"
export LEAN_PATH="$out:$libraries"
"$compiler" --version
for name in Defect Four Cells Geometry Partition Pieces Costs Attain Chord Sectors Cuts Three
do
  "$compiler" -DwarningAsError=true -o "$out/$name.olean" "$name.lean"
done
python3 verify.py
