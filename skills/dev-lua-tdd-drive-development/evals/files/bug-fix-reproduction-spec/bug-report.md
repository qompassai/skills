# Bug report
In the notes store, saving a note whose title contains a '%'
character corrupts the saved file: on load, the title comes back
with the percent signs doubled. Plain titles round-trip fine.
