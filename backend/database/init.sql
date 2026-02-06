-- PostgreSQL initialization script
CREATE SCHEMA IF NOT EXISTS public;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
ALTER DATABASE financial_health SET timezone = 'UTC';
SELECT 1;
