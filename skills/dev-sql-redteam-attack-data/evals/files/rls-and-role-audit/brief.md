# Brief
Target: staging copy of appdb (user's own). Roles in scope: app_rw, agent_reader. Intended matrix: agent_reader SELECT-only on schema app, denylisted from app.credentials; app_rw no DDL. RLS: tenant policies on app.orders for all commands. Stop: any access to real credential data ends the probe.
