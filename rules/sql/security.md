# SQL: security
Load with rules/sql.md when the task touches security.

## Do
- Bind every value as a parameter from the application; never concatenate input into SQL text.
- Give the application its own role with only `SELECT, INSERT, UPDATE, DELETE` on its schema; run migrations with a separate owner role.
- Revoke defaults: `REVOKE ALL ON SCHEMA public FROM PUBLIC;` then grant what each role needs.
- Use Row Level Security for multi-tenant tables: `ALTER TABLE t ENABLE ROW LEVEL SECURITY;` plus `CREATE POLICY ... USING (tenant_id = current_setting('app.tenant_id')::bigint)`.
- Pin `search_path` on every `SECURITY DEFINER` function: `SET search_path = pg_catalog, public`.
- In PL/pgSQL dynamic SQL, quote identifiers with `format('%I', name)` and pass values with `EXECUTE ... USING`.
- Require TLS from clients (`sslmode=verify-full`) and set `password_encryption = 'scram-sha-256'`.
- Cap runaway queries per role: `ALTER ROLE app SET statement_timeout = '5s';`.
- Hash passwords in the application; encrypt sensitive columns or use `pgcrypto` with keys held outside the database.
- Mask or synthesise PII before copying data to non-production environments.
- Enable audit logging (`pgaudit`) for privileged roles.
- Encrypt backups and test a restore on a schedule.

## Avoid
- Connecting as a superuser or the table owner from the application.
- `GRANT ALL` to application roles.
- `EXECUTE 'SELECT ... ' || input` in functions. Use `format` and `USING`.
- Storing API keys or tokens in plain text columns.
- Trusting views alone for access control without RLS or grants.

## Check
- `\dp schema.table` in psql lists privileges per role.
- `SELECT rolname, rolsuper, rolbypassrls FROM pg_roles;`
- `SELECT relname, relrowsecurity FROM pg_class WHERE relkind = 'r' AND relnamespace = 'public'::regnamespace;`
