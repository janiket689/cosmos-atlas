# Cosmos Atlas REST API Design

# Overview

Base URL:

```
/api/v1
```

Authentication:
- JWT Bearer Token
- OAuth (future)

Response Format:

```json
{
  "data": {},
  "meta": {},
  "errors": []
}
```

---

# 1. Search Objects

## Endpoint

GET /search

## Query Parameters

| Parameter | Type | Required |
|-----------|------|----------|
| q | string | Yes |
| type | string | No |
| limit | integer | No |
| offset | integer | No |

Example:

GET /search?q=andromeda&type=galaxy

## Response Schema

```json
{
  "data": {
    "results": [
      {
        "id": "uuid",
        "name": "Andromeda Galaxy",
        "type": "galaxy",
        "distance_ly": 2500000
      }
    ]
  }
}
```

## Errors

- 400 Invalid query
- 429 Rate limited
- 500 Internal server error

---

# 2. Get Object Details

## Endpoint

GET /objects/{id}

## Path Parameters

| Parameter | Type |
|-----------|------|
| id | UUID |

## Response Schema

```json
{
  "data": {
    "id": "uuid",
    "name": "Earth",
    "type": "planet",
    "description": "",
    "coordinates": {},
    "properties": {}
  }
}
```

## Errors

- 404 Object not found
- 500 Server error

---

# 3. Nearby Objects

## Endpoint

GET /objects/{id}/nearby

## Query Parameters

| Parameter | Type |
|-----------|------|
| radius_ly | float |
| limit | integer |

## Response Schema

```json
{
  "data": {
    "objects": []
  }
}
```

## Errors

- 404 Object not found
- 400 Invalid radius

---

# 4. Compare Objects

## Endpoint

POST /compare

## Request Schema

```json
{
  "object_ids": [
    "uuid1",
    "uuid2"
  ]
}
```

## Response Schema

```json
{
  "data": {
    "comparison": {
      "mass": {},
      "radius": {},
      "temperature": {}
    }
  }
}
```

## Errors

- 400 Invalid objects
- 404 Missing object

---

# 5. AI Questions

## Endpoint

POST /ai/chat

## Request Schema

```json
{
  "question": "How large is Sagittarius A*?",
  "object_id": "uuid"
}
```

## Response Schema

```json
{
  "data": {
    "answer": "",
    "citations": [],
    "related_objects": []
  }
}
```

## Errors

- 429 Rate limited
- 503 AI unavailable

---

# 6. Recommendations

## Endpoint

GET /recommendations

## Query Parameters

| Parameter | Type |
|-----------|------|
| object_id | UUID |
| user_id | UUID |

## Response Schema

```json
{
  "data": {
    "recommendations": []
  }
}
```

## Errors

- 404 User not found
- 500 Server error

---

# 7. Favorites

## List Favorites

GET /favorites

Response:

```json
{
  "data": {
    "favorites": []
  }
}
```

---

## Add Favorite

POST /favorites

Request:

```json
{
  "object_id": "uuid"
}
```

Response:

```json
{
  "data": {
    "saved": true
  }
}
```

---

## Remove Favorite

DELETE /favorites/{id}

Response:

```json
{
  "data": {
    "deleted": true
  }
}
```

## Errors

- 401 Unauthorized
- 404 Favorite not found

---

# Common Error Schema

```json
{
  "errors": [
    {
      "code": "OBJECT_NOT_FOUND",
      "message": "Object not found"
    }
  ]
}
```

---

# Pagination

Supported on collection endpoints:

```json
{
  "meta": {
    "limit": 20,
    "offset": 0,
    "total": 1000
  }
}
```

---

# API Versioning

Current version:

```
/api/v1
```

Future:

```
/api/v2
```

---

# Rate Limits

Anonymous:
- 100 requests/minute

Authenticated:
- 1000 requests/minute

AI Endpoints:
- 30 requests/minute

---

# Recommended FastAPI Structure

```text
app/
├── api/
├── services/
├── repositories/
├── schemas/
├── models/
├── auth/
└── core/
```

This API design supports AI-powered search, exploration, recommendations, and future scaling to millions of cosmic objects.
