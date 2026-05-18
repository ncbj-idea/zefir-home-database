CREATE EXTENSION postgis;
DO
$$
BEGIN
    IF NOT EXISTS (
        SELECT
        FROM pg_catalog.pg_roles
        WHERE rolname = 'airflow') THEN
        CREATE ROLE airflow LOGIN PASSWORD 'airflow';
    END IF;
END
$$;

CREATE SCHEMA IF NOT EXISTS airflow AUTHORIZATION airflow;
CREATE SCHEMA IF NOT EXISTS etl;

UPDATE pg_extension
  SET extrelocatable = true
	WHERE extname = 'postgis';

ALTER EXTENSION postgis
  SET SCHEMA etl;