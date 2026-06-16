# Cosmos Atlas User Journeys

# Overview

This document defines end-to-end user journeys for core Cosmos Atlas experiences. Each flow includes user actions, UI screens, backend interactions, API calls, and success criteria.

---

# 1. Search for an Object

## Goal
Enable users to instantly locate and explore any cosmic object.

## User Actions
1. Open Cosmos Atlas.
2. Click search bar.
3. Type object name (e.g., "Andromeda Galaxy").
4. Select search result.
5. View object details.
6. Begin exploration.

## Screens
- Home Screen
- Search Overlay
- Search Results
- Object Detail Page
- Universe Viewer

## Backend Interactions
- Query search index
- Resolve aliases
- Fetch object metadata
- Load 3D coordinates
- Cache results

## API Calls

GET /api/search?q=andromeda

GET /api/objects/{objectId}

GET /api/coordinates/{objectId}

## Success Criteria
- Search returns results in <500 ms
- User opens object page
- 95% search success rate

---

# 2. Explore a Galaxy

## Goal
Allow immersive exploration of galactic structures.

## User Actions
1. Open galaxy page.
2. Enter 3D viewer.
3. Zoom and rotate.
4. Inspect regions.
5. Explore related objects.

## Screens
- Galaxy Detail Page
- 3D Universe Viewer
- Related Objects Panel

## Backend Interactions
- Stream spatial data
- Load textures
- Fetch child objects
- Calculate visibility

## API Calls

GET /api/galaxies/{id}

GET /api/galaxies/{id}/objects

GET /api/spatial/{id}

## Success Criteria
- Smooth navigation at 60 FPS
- User visits multiple regions
- High session duration

---

# 3. Compare Two Planets

## Goal
Enable side-by-side understanding of planets.

## User Actions
1. Select first planet.
2. Add to comparison.
3. Select second planet.
4. Open compare view.
5. Review differences.

## Screens
- Planet Page
- Compare Drawer
- Comparison Screen

## Backend Interactions
- Fetch object properties
- Normalize units
- Generate comparison insights

## API Calls

GET /api/objects/{planetA}

GET /api/objects/{planetB}

POST /api/compare

## Success Criteria
- Comparison loads under 2 seconds
- User understands differences
- High comparison usage

---

# 4. Ask AI About a Black Hole

## Goal
Provide conversational scientific exploration.

## User Actions
1. Open black hole page.
2. Open AI chat.
3. Ask question.
4. Read response.
5. Ask follow-up.

## Screens
- Object Page
- AI Chat Panel
- Suggested Questions

## Backend Interactions
- Retrieve object context
- Query knowledge graph
- Generate grounded answer

## API Calls

POST /api/ai/chat

POST /api/ai/context

GET /api/objects/{id}

## Success Criteria
- Response <5 seconds
- High satisfaction score
- Low hallucination rate

---

# 5. Discover Nearby Objects

## Goal
Encourage exploration through proximity.

## User Actions
1. Open object.
2. Click "Nearby Objects".
3. Browse neighbors.
4. Jump to new destination.

## Screens
- Object Page
- Nearby Panel
- Universe Viewer

## Backend Interactions
- Spatial search
- Distance calculations
- Ranking algorithm

## API Calls

GET /api/nearby/{id}

GET /api/spatial/neighbors/{id}

## Success Criteria
- Multiple objects explored
- Discovery adoption >40%
- Increased session depth

---

# 6. Save Favorite Locations

## Goal
Allow users to build a personal universe.

## User Actions
1. Open object.
2. Click favorite.
3. View saved objects.
4. Revisit locations.

## Screens
- Object Page
- Favorites Panel
- User Library

## Backend Interactions
- Store bookmarks
- Sync user state
- Retrieve saved items

## API Calls

POST /api/favorites

GET /api/favorites

DELETE /api/favorites/{id}

## Success Criteria
- High save rate
- Increased retention
- Frequent revisits

---

# 7. Share Discoveries

## Goal
Enable users to share cosmic exploration.

## User Actions
1. Discover object.
2. Click share.
3. Generate link or image.
4. Share externally.

## Screens
- Object Page
- Share Modal
- Preview Screen

## Backend Interactions
- Generate snapshot
- Create share URL
- Track engagement

## API Calls

POST /api/share

GET /api/share/{id}

POST /api/snapshot

## Success Criteria
- High share rate
- Referral growth
- Increased acquisition

---

# Cross-Cutting Systems

Core backend services:

- Search Service
- Object Metadata Service
- Spatial Engine
- Knowledge Graph
- AI Service
- Rendering Engine
- User Service
- Analytics Service

The ultimate goal of every journey is to make users feel they are exploring the universe rather than reading about it.
