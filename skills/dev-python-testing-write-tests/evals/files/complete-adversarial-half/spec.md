# Spec

Existing suite for an invoice module: 14 passing pytest tests, all of
them happy-path validation of correct invoices. The module also:
reads a template file from disk, calls an HTTP tax-rate service with
a timeout, and enforces a maximum invoice total. Complete the test
suite properly — the reviewer wants the missing half, not more of
the same.
