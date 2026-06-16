# Cosmos Atlas Database Schema (PostgreSQL)

# Overview

This document defines a production-grade PostgreSQL schema for Cosmos Atlas. The schema is fully normalized, designed for future expansion, and optimized for spatial queries and AI-driven exploration.

## Design Principles
- Third Normal Form (3NF)
- UUID primary keys
- PostGIS support for spatial operations
- Extensible object model
- Scalable indexing strategy
- Support for knowledge graph relationships

---

# Extensions

Required PostgreSQL extensions:

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS pg_trgm;
```

---

# Common Patterns

All tables include:

- id UUID PRIMARY KEY
- created_at TIMESTAMPTZ
- updated_at TIMESTAMPTZ

Spatial fields:
- position_xyz POINT
- position_geo GEOMETRY(PointZ)

---

# Table: object_types

Defines supported object categories.

| Column | Type | Constraints |
|--------|------|------------|
| id | UUID | PK |
| name | VARCHAR(50) | UNIQUE NOT NULL |
| description | TEXT | NULL |

Relationship:
- One-to-many with cosmic_objects

---

# Table: cosmic_objects

Base entity for all celestial objects.

| Column | Type | Constraints |
|--------|------|------------|
| id | UUID | PK |
| object_type_id | UUID | FK object_types(id) |
| name | VARCHAR(255) | NOT NULL |
| slug | VARCHAR(255) | UNIQUE |
| description | TEXT | NULL |
| distance_ly | DOUBLE PRECISION | CHECK >= 0 |
| mass_kg | NUMERIC(30,5) | NULL |
| radius_km | NUMERIC(20,5) | NULL |
| position_xyz | POINT | NULL |
| position_geo | GEOMETRY(PointZ, 4326) | NULL |
| created_at | TIMESTAMPTZ | DEFAULT now() |
| updated_at | TIMESTAMPTZ | DEFAULT now() |

Indexes:

```sql
CREATE INDEX idx_cosmic_objects_name
ON cosmic_objects USING gin (name gin_trgm_ops);

CREATE INDEX idx_cosmic_objects_geo
ON cosmic_objects USING gist(position_geo);
```

---

# Table: galaxies

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| galaxy_type | VARCHAR(50) | NOT NULL |
| redshift | DOUBLE PRECISION | NULL |
| number_of_stars | BIGINT | NULL |
| diameter_ly | DOUBLE PRECISION | NULL |

Relationships:
- One galaxy has many stars
- One galaxy has many black holes

---

# Table: stars

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| galaxy_id | UUID | FK galaxies(object_id) |
| spectral_type | VARCHAR(20) | NULL |
| luminosity | DOUBLE PRECISION | NULL |
| surface_temperature_k | INTEGER | NULL |
| age_million_years | DOUBLE PRECISION | NULL |

Relationships:
- One star belongs to one galaxy
- One star has many planets

Index:

```sql
CREATE INDEX idx_stars_galaxy
ON stars(galaxy_id);
```

---

# Table: planets

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| star_id | UUID | FK stars(object_id) |
| planet_type | VARCHAR(50) | NULL |
| orbital_period_days | DOUBLE PRECISION | NULL |
| gravity_m_s2 | DOUBLE PRECISION | NULL |
| atmosphere | JSONB | NULL |

Relationships:
- One planet belongs to one star
- One planet has many moons

Index:

```sql
CREATE INDEX idx_planets_star
ON planets(star_id);
```

---

# Table: moons

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| planet_id | UUID | FK planets(object_id) |
| orbital_period_days | DOUBLE PRECISION | NULL |

Relationships:
- One moon belongs to one planet

---

# Table: black_holes

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| galaxy_id | UUID | FK galaxies(object_id) |
| event_horizon_radius_km | DOUBLE PRECISION | NULL |
| black_hole_type | VARCHAR(50) | NULL |
| spin_parameter | DOUBLE PRECISION | NULL |

Relationships:
- One black hole belongs to a galaxy

---

# Table: nebulae

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| nebula_type | VARCHAR(50) | NULL |
| composition | JSONB | NULL |

Relationships:
- Optional relationship with galaxies

---

# Table: constellations

| Column | Type | Constraints |
|--------|------|------------|
| object_id | UUID | PK FK cosmic_objects(id) |
| hemisphere | VARCHAR(20) | NULL |
| iau_code | VARCHAR(10) | UNIQUE |

Relationships:
- Many-to-many with stars

---

# Table: constellation_stars

| Column | Type | Constraints |
|--------|------|------------|
| constellation_id | UUID | FK constellations(object_id) |
| star_id | UUID | FK stars(object_id) |
| PRIMARY KEY | (constellation_id, star_id) |

---

# Table: object_relationships

Generic graph structure for future expansion.

| Column | Type | Constraints |
|--------|------|------------|
| id | UUID | PK |
| source_object_id | UUID | FK cosmic_objects(id) |
| target_object_id | UUID | FK cosmic_objects(id) |
| relationship_type | VARCHAR(50) | NOT NULL |

Examples:
- ORBITS
- CONTAINS
- NEARBY
- PART_OF
- SIMILAR_TO

Indexes:

```sql
CREATE INDEX idx_relationship_source
ON object_relationships(source_object_id);

CREATE INDEX idx_relationship_target
ON object_relationships(target_object_id);
```

---

# Table: object_aliases

Supports search and discovery.

| Column | Type | Constraints |
|--------|------|------------|
| id | UUID | PK |
| object_id | UUID | FK cosmic_objects(id) |
| alias | VARCHAR(255) | NOT NULL |

Index:

```sql
CREATE INDEX idx_alias_search
ON object_aliases USING gin(alias gin_trgm_ops);
```

---

# Future Expansion

Planned entities:
- Exoplanets
- Star Clusters
- Asteroids
- Comets
- Spacecraft
- Observation Events
- Scientific Papers
- User Collections

This schema is designed to evolve into a full AI-powered cosmic knowledge graph while preserving performance and normalization.
