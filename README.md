📘 Business & Technical Specification Document
Project Name (proposed): Singh Academy ?
Logo concept:
A minimal open book with a rising gradient spark/star in the center (signifying growth and illumination).
Flat modern style, works in dark and light themes, scalable as app icon + web logo.

1. Executive Summary
Edvora is an AI-powered exam preparation app that generates practice questions, flashcards, and adaptive tests from any course (Java, Biology, Accounting, etc.). Students practice in multiple modes, receive personalized coaching feedback, and track progress with dashboards.

The product is built to be scalable (generic course engine), cross-platform (iOS + Android), and production-ready, with a target MVP launch in 2 months.

2. Core Ideas & Features
Scalability (Generic Course Engine)
 Load any course material → generate 10k+ questions/flashcards. Deploy subject-specific versions quickly.
Adaptive Learning
 LLM analyzes results → recommends weak topics. Personalized next test generation.
Multiple Learning Modes


Tests (MCQs, short answer).
Flashcards (SM-2 spaced repetition).


Student Growth Tracking
 Dashboards for progress by topic, accuracy, and speed.
 Gamification: streaks, badges, leaderboards.
Adaptive Testing Loop
 Each test → follow-up test on weak areas.
Course Upload Pipeline
 Teachers/creators upload textbooks/slides → AI extracts knowledge & builds Q&A.
Analytics Dashboard (Future)
 Teachers see class-wide performance & topic weaknesses.



3. Challenges & Risks
Quality of Generated Questions → solved with validation layers, Bloom’s taxonomy tagging, deduplication, QA dashboard.
Data Privacy & Cheating → per-user isolation, secure sync, no shared answer keys.
Copyright → only ingest licensed content, store citations for traceability.



4. Domain for MVP
Java Programming
Clear syllabus, strong demand, structured material.



5. App Store & Play Store Requirements
Published Privacy Policy & Terms of Service.
Data safety labels (App Store, Play Store).
Accurate IAP/subscription descriptions.
Minimum OS: Android 8+, iOS 14+.
Accessibility compliance (screen readers, large fonts, color contrast).



6. Social Media & Marketing
Instagram/TikTok: daily flashcard reels, exam tips.
LinkedIn: institution partnerships, teacher dashboards.
Twitter/X: “Java question of the day,” study threads.
YouTube Shorts: success stories, “5 min study tips.”
SEO/ASO: optimize app store keywords (“Java MCQs,” “exam prep”).
Retention loops: push/email reminders for weak topics, weekly summaries.

7. Technology Stack
Frontend (Flutter)
State: Riverpod
HTTP: Dio (retry + SSL pinning)
Local DB: Drift (offline, isolates for heavy inserts)
Secure Storage: flutter_secure_storage
Push Notifications: Firebase Cloud Messaging
In-App Purchases: RevenueCat (linked with backend entitlements)
Analytics: Firebase + Amplitude
Accessibility: semantic labels, text scaling, a11y tests
Performance: 60/120Hz, lazy-loaded assets, caching for math/diagrams


Backend (FastAPI)
Runtime: FastAPI + Uvicorn + Gunicorn
ORM: SQLAlchemy 2.0 (asyncpg)
Migrations: Alembic
Auth: JWT (pyjwt/jose), Argon2id password hashing
Rate limiting: slowapi (Redis)
Caching: Redis per-endpoint TTL
Security: strict CORS, request size limits, admin IP allowlist, audit logs
Contract tests: Dredd/pytest


Workers & LLM
Queue: Celery (Redis broker)
LLM Generation: vLLM (Llama) → bulk Q&A generation, token/time caps
Validation: secondary “judge” model, similarity filter, acceptance metrics
Embeddings: sentence-transformers → Qdrant
Data Stores
Postgres: OLTP, JSONB metadata, WAL archiving, PITR, RLS for tenants
Qdrant: semantic vector search (similar questions, remedial recs)
Redis: TLS, key TTL hygiene, separate DBs for cache vs. queues
S3/MinIO: versioned, SSE-KMS, signed URLs for content packs


Observability & Ops
Metrics: Prometheus + Grafana
Tracing: OpenTelemetry (X-Request-ID propagation)
Errors: Sentry (API, app, workers)
CI/CD: GitHub Actions → Docker → Kubernetes (blue/green deploys, canary rollout)
Secrets: HashiCorp Vault / Doppler
Updates: Decide between Shorebird (hot reload) or store-only updates.

8. Database Design (MVP)
Key Tables:
user(id, email, plan, created_at)
course(id, title, syllabus_outline JSONB)
topic(id, course_id, name, parent_topic_id, path ltree)
question(id, course_id, topic_id, stem, type, difficulty, bloom_level, rationale, version, hash, meta JSONB, created_at)
option(id, question_id, text, is_correct)
flashcard(id, topic_id, front, back)
session(id, user_id, mode, filters JSONB, total, created_at, status)
attempt(id, session_id, user_id, question_id, answer, correct, time_ms, created_at)
mastery(user_id, topic_id, score FLOAT, sm2 JSONB, updated_at)


Indexes:
Partial index: active questions (deprecated_at IS NULL).
(course_id, topic_id) on question.
(user_id, created_at) on attempt.



9. Security Checklist
HTTPS everywhere + HSTS.
JWT tokens (≤30m) + rotating refresh tokens.
Argon2id for password hashing.
Redis TLS + authentication.
Postgres RLS for tenant isolation.
Secrets in Vault, never hardcoded.
S3 buckets private + SSE-KMS encryption.
Full pen-test before school/institution rollout.

10. Testing Plan
Backend: unit tests, API contract tests, property-based validation, Locust load tests.
Workers: deterministic generation tests, golden sample regression checks.
Mobile: widget, golden UI, integration flows, offline mode, accessibility tests.
E2E: “seed → session → answer → summary → recs → flashcards due.”
Chaos: DB replica failover drills, queue outage, Redis rate-limit simulations.



11. SLOs & Budgets
API latency: p95 <150ms (reads), <300ms (writes).
App: cold start ≤2s, frame ≤16ms.
Data loss: RPO ≤15m, RTO ≤60m.
LLM budget: <$0.02 per active student/day.
QA gates: item acceptance ≥92%, duplicate rate ≤1.5%.

12. Go-Live Checklist
Privacy Policy + TOS published.
App Store/Play Store data safety forms accurate.
Backups tested (restore staging).
Blue/green deploy tested.
Alerts on SLO breaches.
Kill switch for faulty course drops.
Support team & incident runbooks in place.



13. Timeline (2 Months to MVP)
Week 1–2
Backend scaffold (FastAPI, Postgres schema, Auth).
Flutter scaffold (auth, navigation, state).
Week 3–4
Implement test/flashcard modes.
Integrate Drift offline DB.
Ingest Java course content.
Week 5–6
Add mastery tracking & dashboards.
GPT summary integration.
Basic analytics (Firebase + Amplitude).
Week 7
QA (unit, E2E, chaos).
Security hardening.
Store compliance.
Week 8
App Store & Play Store submission.
Pilot launch (Java course).

14. Membership Cost (Pricing Strategy)
B2C (students)
Free tier
20 questions/day
10 flashcards/day
No detailed feedback
Premium – $17.99/month or $159.99/year
Unlimited questions & flashcards
Personalized coaching summaries (GPT)
Detailed mastery dashboards
Offline course packs


B2B (Institutions/Teachers)
$5–10/student/month (volume-based).
White-label deployment.
Admin dashboards & class analytics.

15. Missing but Required for Growth
Design system & UI flows (wireframes, typography, dark/light modes).
Gamification mechanics (badge tiers, streak recovery, leaderboard scope).
Content QA dashboard (approve/reject AI-generated questions).
Customer acquisition strategy (SEO/ASO, ambassador program).
Support infrastructure (FAQ site, chat, refund workflow).
Legal docs (data retention, COPPA/FERPA compliance).
Institution mode (RBAC, class_id support).
Product analytics schema (events for cohort/retention analysis).



