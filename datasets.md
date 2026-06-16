# Cosmos Atlas Astronomy Datasets

# Overview

This document evaluates public astronomy datasets suitable for Cosmos Atlas. Priority is given to NASA, ESA, SIMBAD, Gaia, and the NASA Exoplanet Archive.

Selection criteria:
- Scientific quality
- API availability
- CSV export
- License openness
- Ease of integration
- Spatial metadata availability

---

# 1. Stars — Gaia DR3

Source Organization:
- ESA (European Space Agency)

Dataset:
- Gaia Data Release 3 (DR3)

API Availability:
- Yes (Gaia Archive TAP API)

CSV Availability:
- Yes

Number of Records:
- ~1.8 billion sources

License:
- Open scientific data with attribution

Key Columns:
- source_id
- ra
- dec
- parallax
- pmra
- pmdec
- radial_velocity
- phot_g_mean_mag
- bp_rp

Ease of Integration:
- Medium
- Requires filtering and ETL

Best Use:
- Star catalog
- Distances
- Spatial navigation

References:
- ESA Gaia Archive
- TAP interface

---

# 2. Exoplanets — NASA Exoplanet Archive

Source Organization:
- NASA / Caltech IPAC

API Availability:
- Yes (REST + TAP API)

CSV Availability:
- Yes

Number of Records:
- 6,000+ confirmed exoplanets

License:
- Public domain / NASA data

Key Columns:
- pl_name
- hostname
- sy_dist
- pl_rade
- pl_bmasse
- pl_orbper
- discoverymethod

Ease of Integration:
- Very Easy

Best Use:
- Exoplanets
- Host stars
- Planetary systems

---

# 3. Galaxies — SIMBAD

Source Organization:
- CDS Strasbourg

API Availability:
- Yes

CSV Availability:
- Yes

Number of Records:
- Millions of objects

License:
- Scientific use with attribution

Key Columns:
- main_id
- ra
- dec
- object_type
- redshift

Ease of Integration:
- Medium

Best Use:
- Galaxy metadata
- Cross-identification

---

# 4. Black Holes — Open Black Hole Catalogs

Source Organization:
- NASA / Literature Aggregations

API Availability:
- Limited

CSV Availability:
- Yes

Number of Records:
- Thousands

Key Columns:
- name
- mass
- distance
- host_galaxy

Ease of Integration:
- Medium

Best Use:
- Black hole explorer

---

# 5. Nebulae — NGC/IC Catalog

Source Organization:
- NGC Project

API Availability:
- Limited

CSV Availability:
- Yes

Number of Records:
- 13,000+

Key Columns:
- object_name
- type
- ra
- dec
- constellation

Ease of Integration:
- Easy

Best Use:
- Nebula visualization

---

# 6. Solar System Planets — NASA PDS

Source Organization:
- NASA Planetary Data System

API Availability:
- Yes

CSV Availability:
- Yes

Number of Records:
- Curated datasets

License:
- Public domain

Key Columns:
- radius
- mass
- orbital_period
- temperature

Ease of Integration:
- Easy

Best Use:
- Solar system objects

---

# 7. SIMBAD Database

Source Organization:
- CDS Strasbourg

API Availability:
- Yes

CSV Availability:
- Yes

Number of Records:
- Tens of millions

License:
- Attribution required

Key Columns:
- identifiers
- object type
- coordinates
- bibliography

Ease of Integration:
- Medium

Best Use:
- Universal object resolver
- Alias lookup

---

# MVP Dataset Recommendations

## Required for MVP

1. Gaia DR3
Purpose:
- Stars
- Distances
- Coordinates

2. NASA Exoplanet Archive
Purpose:
- Planets
- Exoplanets
- Host systems

3. SIMBAD
Purpose:
- Object search
- Cross references

4. NGC/IC Catalog
Purpose:
- Nebulae
- Deep sky objects

5. Curated Black Hole Catalog
Purpose:
- Black holes

---

# Recommended Architecture

Ingestion Pipeline:

External Dataset
        ↓
ETL Pipeline
        ↓
Normalization Layer
        ↓
PostgreSQL + PostGIS
        ↓
Knowledge Graph
        ↓
Search Index
        ↓
Cosmos Atlas API

---

# Integration Complexity

| Dataset | Complexity |
|---------|------------|
| NASA Exoplanet Archive | Easy |
| Gaia DR3 | Medium |
| SIMBAD | Medium |
| NGC/IC | Easy |
| NASA PDS | Easy |
| Black Hole Catalogs | Medium |

---

# Final Recommendation

MVP Stack:

- Gaia DR3 for stars and spatial coordinates
- NASA Exoplanet Archive for planets and exoplanets
- SIMBAD for universal search and aliases
- NGC/IC for nebulae
- Curated black hole datasets

This combination provides broad coverage with manageable integration complexity and scales toward a full AI-powered universe atlas.
