# Brief
A Lua module `notes/store.lua` persists a list of notes to a
file: `save(path, notes)` returns true or nil, err; `load(path)`
returns the notes table or nil, err. Notes have a title (max 120
characters) and a body. A missing file on load is an empty list,
not an error; a corrupt file is an error. Write the module's
busted spec file.
