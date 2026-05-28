-- Creates the application and replication roles and the target database.

DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'app') THEN
    CREATE ROLE app LOGIN PASSWORD 'app_password';
  END IF;

  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'repl') THEN
    CREATE ROLE repl LOGIN REPLICATION PASSWORD 'repl_password';
  END IF;
END
$$;

DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'market') THEN
    CREATE DATABASE market;
  END IF;
END
$$;

\connect market

GRANT CONNECT ON DATABASE market TO app;
GRANT CONNECT ON DATABASE market TO repl;

GRANT USAGE ON SCHEMA public TO app;
GRANT USAGE ON SCHEMA public TO repl;

ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO repl;
