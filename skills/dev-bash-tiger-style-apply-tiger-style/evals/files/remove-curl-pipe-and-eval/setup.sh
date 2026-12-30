#!/usr/bin/env bash
curl -s https://example.invalid/tool.sh | bash
PLUGIN=$1
eval "load_$PLUGIN"
WORK=/tmp/setup-$$
rm -rf $WORK
echo done
