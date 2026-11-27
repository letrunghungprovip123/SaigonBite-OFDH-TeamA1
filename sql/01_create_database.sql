-- ============================================================================
-- SaigonBite — Online Food Delivery Hub Platform (OFDH)
-- File: sql/01_create_database.sql
-- Author: Le Trung Hung (522H0032) — Team A1
-- Purpose: Database initialization & SQLite/ANSI runtime settings
-- ============================================================================

-- Note:
-- For SQLite (local runtime & automated test suite), the database file
-- `data/saigonbite_ofdh.db` is created automatically on connection.
-- For MySQL / PostgreSQL deployment, uncomment the statements below:
--
-- CREATE DATABASE IF NOT EXISTS saigonbite_ofdh
--     CHARACTER SET utf8mb4
--     COLLATE utf8mb4_unicode_ci;
-- USE saigonbite_ofdh;

-- SQLite mandatory relational & concurrency settings (enforced on every connection):
PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;
