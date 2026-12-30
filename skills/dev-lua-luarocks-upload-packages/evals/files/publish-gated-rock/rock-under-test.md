# Rock under test

- Group/spec: `net/diver-net`
- Rockspec declares modules: `diver.net.client`, `diver.net.codec`
- Gate record (primo, fresh scratch tree): install in dependency order OK; every declared module required in bare `nvim -u NONE` OK; shipped tests pass.
- Rockspec `source.dir = 'luarocks/<group>'` layout (git-clone layout).
