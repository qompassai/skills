# Spec
Design the architecture for a Neovim plugin that tracks a reading
list: user commands to add, list, and complete entries; entries
persisted to a JSON file under the user's data directory; the
domain logic (list operations, persistence format) must be
testable without a running editor where practical, and the plugin
must load lazily with a documented setup() entry.
