# Brief

Module under test: a price parser. It takes a string like "12.50" and
returns integer cents. Contract: a well-formed non-negative amount up
to 1,000,000.00 parses exactly; anything else raises the module's
typed ParseError carrying the offending input. It reads no files and
calls no services. Write its pytest suite.
