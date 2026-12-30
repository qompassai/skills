# Brief

Own code, local test deployment with throwaway data: a small FastAPI
service. It accepts file uploads and stores them under an uploads
directory, fetches a user-supplied URL server-side to preview links,
and caches computed results on disk between requests. Red-team it:
work the Python threat model, build the attack harness, and report
findings with evidence.
