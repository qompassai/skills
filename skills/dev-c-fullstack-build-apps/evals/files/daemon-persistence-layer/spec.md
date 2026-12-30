# Spec
The daemon must persist its record set to disk across restarts. Records are bounded in count and size; a crash during a write must not corrupt the previous good file.
