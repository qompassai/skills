#!/bin/sh
# Recreates the fixture repo state described in repo-state.md (run inside a scratch clone).
set -eu
git init -q fixture-repo && cd fixture-repo
git config user.email fixture@example.invalid && git config user.name fixture
printf 'base\n' > lua/mappings/datamap.lua
printf 'base\n' > README.md
git add -A && git commit -qm base
printf 'owner WIP edit, not committed\n' >> lua/mappings/datamap.lua
printf 'task edit, not committed\n' >> README.md
printf 'untracked scratch\n' > notes-scratch.txt
