#!/usr/bin/env bash
set -euo pipefail
VERSION=$(cat version.txt)
curl -sO https://example.invalid/app-$VERSION.tar.gz
tar -xf app-$VERSION.tar.gz
cp app/bin/tool /usr/local/bin/
