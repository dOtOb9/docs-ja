#!/bin/bash
# nyc データベースを作成し、ワークショップのバックアップを復元する
set -euo pipefail

backup=$(find /data -name nyc_data.backup -print -quit)

createdb --username "$POSTGRES_USER" nyc
psql --username "$POSTGRES_USER" --dbname nyc -v ON_ERROR_STOP=1 <<'SQL'
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_raster;
CREATE EXTENSION IF NOT EXISTS postgis_topology;
SQL

# 拡張機能が作成済みという警告でも終了コードが0以外になるため、結果はデータで確認する
pg_restore --username "$POSTGRES_USER" --dbname nyc --no-owner "$backup" \
  || echo "pg_restore が警告を出しました。データを確認します。"

psql --username "$POSTGRES_USER" --dbname nyc -v ON_ERROR_STOP=1 <<'SQL'
DO $$
BEGIN
  IF (SELECT count(*) FROM nyc_neighborhoods) = 0
     OR (SELECT count(*) FROM nyc_census_blocks) = 0
     OR (SELECT count(*) FROM nyc_streets) = 0
     OR (SELECT count(*) FROM nyc_subway_stations) = 0 THEN
    RAISE EXCEPTION 'ワークショップのデータを復元できませんでした';
  END IF;
END
$$;
ANALYZE;
SQL
