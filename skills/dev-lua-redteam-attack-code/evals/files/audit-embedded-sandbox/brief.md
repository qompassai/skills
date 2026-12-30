# Brief
The user's application embeds a Lua scripting layer for user
automation scripts. Scripts are loaded with a hand-built
environment table intended to exclude os, io, and debug. The
user has authorized a red-team pass on this build, on the test
host, to determine whether the sandbox actually holds before the
feature ships.
