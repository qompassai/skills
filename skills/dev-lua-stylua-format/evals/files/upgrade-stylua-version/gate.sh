#!/usr/bin/env bash
# Tree gate script. StyLua pinned at 2.6.0
# (branch of record: pax/stylua-260-adoption-20261208).
set -euo pipefail
STYLUA_VERSION="2.6.0"
stylua --check --config-path stylua.toml .
