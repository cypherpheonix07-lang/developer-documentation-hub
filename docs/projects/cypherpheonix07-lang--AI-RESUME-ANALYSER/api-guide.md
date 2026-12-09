# Developer Guide: AI Resume Analyser

## API Interaction

The ARA platform exposes a RESTful API for integration.

### Authentication

All requests must include a Bearer JWT token in the Authorization header.
`Authorization: Bearer <your_token>`

### Workflow

1. **Upload**: Send a POST request to `/resumes/upload`.
2. **Poll**: check status at `/resumes/{id}/status`.
3. **Query**: Filter candidates using semantic search via `/resumes/match`.

## System Requirements

- Node.js 20+
- Python 3.10+
- Tika Server (automatically managed by the Python client)
- Pinecone Index (Dimension: 384, Metric: Cosine)
