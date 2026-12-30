# Spec

Own codebase, audit-and-attack pass focused on data loading. The
codebase: loads YAML configuration files, reads a result cache
written to disk by an earlier version of the same tool, builds SQL
queries in a reporting module, and installs dependencies with uv
from pyproject.toml plus one extra package index. Census the
surfaces for the relevant threat classes, attack what is there, and
record checked negatives for what is not.
