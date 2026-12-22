# Generate the SCIP index that bloch consumes, on demand.
# The index is a generated artefact: gitignored, never committed.
scip:
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p .scip
    if command -v scip-python >/dev/null 2>&1; then
        scip-python index . --output .scip/index.scip
    else
        echo "scip: no SCIP indexer found (need scip-python on PATH)" >&2
        exit 1
    fi
