# PRD: AI Resume Analyser (ARA)

## Product Overview
AI Resume Analyser (ARA) is a production-grade platform designed to streamline the recruitment process. It leverages machine learning to extract structured data from resumes, score candidates against specific job profiles, and provide explainable insights for recruiters.

## Target Audience
- **Recruiters**: To quickly filter and rank candidates.
- **Hiring Managers**: To understand why a candidate is a good fit.
- **Candidates**: (Future phase) To receive feedback on their resume.

## Key Features
1. **Resume Ingestion**: Support for PDF, DOCX, and TXT formats.
2. **Automated Parsing**: Extraction of contact info, education, experience, and skills using NLP.
3. **Job Profile Matching**: Configurable scoring weights for skills, years of experience, and seniority.
4. **Explainability**: SHAP-like visualizations or token highlighting to show *why* a score was given.
5. **Real-time Dashboard**: Analytics on candidate pipelines and processing status.
6. **Security & Compliance**: GDPR-compliant data handling, virus scanning, and RBAC.

## Data Model
- **User**: Authentication and profile data.
- **Job Profile**: Title, description, required skills (with weights), education requirements.
- **Resume**: Raw file reference, processing status.
- **Analysis**: Parsed JSON, embeddings reference, scores, and explainability data.

## Tech Stack
- **Frontend**: Next.js 15, Tailwind CSS, Shadcn/UI, Recharts.
- **Backend**: Next.js API Routes (Serverless) / Node.js.
- **Database**: PostgreSQL (Supabase).
- **ML**: Python (FastAPI), spaCy, Sentence-Transformers.
- **Infra**: GCP (GKE, Cloud SQL), Terraform.
