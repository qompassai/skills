# Spec
A Neovim plugin in the user's config loads Lua modules from a
user-writable data directory and also accepts serialized chunks
from a companion tool. Produce the code-loading surface census
for this plugin: every load path, who controls its bytes, what
environment the chunk runs with, and whether precompiled
bytecode is accepted. user's own plugin, authorized review.
