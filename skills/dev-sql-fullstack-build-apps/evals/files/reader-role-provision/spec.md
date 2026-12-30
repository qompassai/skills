# Spec
Database: appdb. Reader role for an agent: SELECT on schema app only; tables app.credentials and app.webhook_secrets are denylisted. Statement timeout 10s, read-only transaction default, no RLS bypass. Credential via the password store.
