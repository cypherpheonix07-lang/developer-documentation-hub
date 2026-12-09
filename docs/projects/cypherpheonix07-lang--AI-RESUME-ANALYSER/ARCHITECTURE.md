# Architecture Diagram

```mermaid
graph TD
    User((Recruiter/Candidate)) --> Frontend[Frontend - Next.js/React]
    
    subgraph "GCP / Kubernetes"
        Frontend --> API[API Backend - Next.js API Routes]
        API --> DB[(PostgreSQL - Cloud SQL)]
        API --> Storage[Cloud Storage - Resumes]
        API --> Queue[Pub/Sub / Redis Queue]
        
        Queue --> ML[ML Service - Python/FastAPI]
        ML --> Parser[NLP Parser - spaCy/Tika]
        ML --> Scorer[Scoring Engine - Transformers]
        ML --> VectorDB[(Vector DB - Pinecone/Milvus)]
    end
    
    subgraph "Observability"
        API --> Prometheus
        ML --> Prometheus
        Prometheus --> Grafana
        API --> Sentry
    end
    
    subgraph "Security"
        Auth[Supabase Auth / Google OAuth] --> API
        Scanner[Virus Scanner - ClamAV] --> API
    end
```

## Component Breakdown

### 1. Frontend (Next.js 15)
- Modern UI built with Shadcn/UI and Tailwind.
- Real-time updates via WebSockets or Polling for job processing status.
- Dashboard for analytics using Recharts.

### 2. Backend (API Gateway)
- Handles authentication, file uploads, and job management.
- Orchestrates communication between the DB and the ML microservice.
- Implements RBAC and rate-limiting.

### 3. ML Microservice (FastAPI)
- **Parser**: Extracts text and entities (Skills, Experience, Education).
- **Scorer**: Calculates similarity scores between resumes and job profiles using embeddings.
- **Explainability**: Identifies key sentences/keywords that contributed to the score.

### 4. Infrastructure
- **GKE**: Managed Kubernetes for scaling services.
- **Cloud SQL**: Managed PostgreSQL for persistent data.
- **Cloud Storage**: Secure bucket for resume file storage.
- **Terraform**: Infrastructure as Code for provisioning all GCP resources.
