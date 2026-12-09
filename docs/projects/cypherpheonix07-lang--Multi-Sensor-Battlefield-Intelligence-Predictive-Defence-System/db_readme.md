# Database Strategy: Project KALKI

## Schema Design
The schema is designed for high-performance ingestion of sensor data and real-time retrieval of tracked objects.

### Key Features
- **Spatial Data**: Uses PostGIS `GEOMETRY(POINT, 4326)` for all spatial coordinates.
- **Time-Series Partitioning**: The `track_points` table is partitioned by range on the `ts` column to maintain query performance as data grows.
- **Flexible Payloads**: `JSONB` is used for sensor-specific metadata and classification details.
- **Audit Logging**: A dedicated `audits` table tracks administrative actions and configuration changes.

## Indexing Strategy

- **GIST Indexes**: Applied to all geometry columns (`current_position`, `position`, `geom`) for fast spatial lookups.
- **Composite Indexes**: `(track_id, ts DESC)` on `track_points` for rapid trajectory reconstruction.
- **B-Tree Indexes**: Applied to frequently filtered columns like `status` and `timestamp`.

## Retention Policy

- **Recent Data (Hot)**: Last 30 days stored in active partitions.
- **Historical Data (Cold)**: Partitions older than 30 days are exported to object storage (S3/GCS) and dropped from Postgres.

## Migration Guide

1. Ensure PostGIS is installed on the PostgreSQL server.
2. Run `psql -f sql/schema_ddl.sql` to initialize the schema.
3. Use Alembic for future incremental updates.
