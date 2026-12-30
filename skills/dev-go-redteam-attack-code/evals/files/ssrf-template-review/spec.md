# Spec — SSRF and template surfaces

Authorised engagement, owner's own code. Target service fetches
a user-supplied URL for previews and renders notification
emails from templates. Probe: SSRF (loopback, redirect chains,
unbounded response bodies) and template handling (which package
renders HTML, whether user text can become template source).
Local instance only; reached data named by class, never copied.
