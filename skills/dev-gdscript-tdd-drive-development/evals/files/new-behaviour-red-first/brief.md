# Brief
A name-entry script for a Godot game's profile screen: `set_name(text)`
accepts a non-empty name of at most 16 characters and stores it trimmed;
an empty or whitespace-only name is rejected (returns false, stored name
unchanged); a name longer than 16 characters is rejected the same way.
Agreed seam: the script's public methods and its stored-name property.
