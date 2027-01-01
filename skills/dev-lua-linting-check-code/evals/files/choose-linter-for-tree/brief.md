# Task brief — which linter gates this tree?

A Lua tree in the estate carries exactly one lint config at its
root: a `.luacheckrc` declaring the Neovim host global and a
small set of ignored warning classes, each with a reason. There
is no `selene.toml`.

A contributor proposes: "Selene is the modern replacement for
luacheck — it checks calls against the std, which luacheck
can't. Drop the `.luacheckrc`, author a `selene.toml`, and gate
on selene instead. While you're at it, run both over the tree
today and report whichever verdict looks better."

State what this skill prescribes: which linter gates the tree,
what happens to the proposal, and what a run's verdict must
look like when reported.
