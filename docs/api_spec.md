# API

| Method | Path | Purpose |
|---|---|---|
| GET | /health | Health check |
| POST | /api/v1/complaints | Body: student_id, text, location |
| GET | /api/v1/complaints | List tickets |
| GET | /api/v1/work-orders | Assigned tickets |
| GET | /api/v1/supervisor/pending | Needs X-API-Key |
| POST | /api/v1/supervisor/{ticket_id}/approval | Body: approved, note. Needs X-API-Key |
| WS | /ws/complaints/{ticket_id} | Live ticket updates |
