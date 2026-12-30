# Brief
A small app needs its PostgreSQL data layer: users and orders, money handled exactly, an application role, and an agent reader role that must never see the credentials table. Migrations must be safe on a live table.
