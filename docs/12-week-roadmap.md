# 12-Week Build Roadmap

Detailed week-by-week checklist for building the Cashback & Rewards Processing Platform 2.0. The focus is on backend learning, Angular implementation, Docker, automation, and deployment discipline.

## How to use this roadmap

- Treat each week as a deliverable slice, not just a learning topic.
- Do the backend work first, then build the matching Angular screen or admin view.
- Containerize early, automate often, and keep deployment work incremental.
- When a week is complete, commit it as a checkpoint and move on.

## Interview-friendly roadmap

Use this version when you want to explain the project in an interview. It tells the story in terms of what you built, why it mattered, and what it demonstrates.

| Week | What you build | Why it matters in interviews |
|------|----------------|------------------------------|
| 1 | FastAPI skeleton, `/health`, Angular shell, `.env` setup, Docker basics | Shows you can start a project cleanly and set up a real dev workflow |
| 2 | Register, login, JWT access and refresh tokens, auth forms | Demonstrates secure authentication end to end |
| 3 | PostgreSQL, SQLAlchemy models, Alembic migrations, `/users/me`, auth guard | Shows you can design persistent systems and protect routes |
| 4 | Pytest auth coverage, Docker Compose for backend and DB, repeatable local startup | Proves you can automate and verify the foundation |
| 5 | Transaction APIs and Angular transaction screens | Shows core business workflow design |
| 6 | Wallet ledger, cashback rules, balance views | Demonstrates domain modeling and money-related data handling |
| 7 | RabbitMQ queue, worker, async reward processing | Shows event-driven architecture and background jobs |
| 8 | Redemption flow and notifications | Demonstrates multi-step business processes across services |
| 9 | Admin analytics endpoints and dashboard UI | Shows you can build reporting and admin-facing features |
| 10 | Redis caching and rate limiting | Shows performance thinking and operational maturity |
| 11 | Fraud detection rules and recommendation engine | Shows product intelligence and risk controls |
| 12 | GitHub Actions, Docker image builds, AWS deployment, final hardening | Shows you can ship and operate the system |

### Interview story you can tell

1. I started with a monolith and a repeatable local setup so the whole team could run the app the same way.
2. I built auth first because every other feature depends on identity and access control.
3. I introduced the database, migrations, tests, queues, and cache in the order real systems usually grow.
4. I kept Angular focused on usable business screens, not unnecessary visual complexity.
5. I finished with automation, deployment, and cloud infrastructure so the project behaves like a production system.

## Month 1 - Foundation, auth, and local dev

### Week 1 - Project skeleton and local environment

Backend
- [ ] Confirm the repo structure for backend, frontend, workers, and docker assets.
- [ ] Create the FastAPI app entry point and a `/health` endpoint.
- [ ] Add environment configuration for `DATABASE_URL`, `JWT_SECRET`, and token expiry settings.
- [ ] Create `.env.example` and keep real secrets out of git.

Angular
- [ ] Scaffold the Angular app with routing enabled.
- [ ] Create a shared layout shell with header, sidebar, and content area.
- [ ] Add placeholder routes for login, register, dashboard, and not-found pages.

Docker and deployment learning
- [ ] Learn the difference between an image, a container, a volume, and a network.
- [ ] Understand why `.env` files and Compose are used for local development.
- [ ] Practice `docker build`, `docker run`, and `docker ps` on a simple sample container.

Deliverable
- [ ] One-command local startup plan documented in the repo.
- [ ] A running backend health endpoint.
- [ ] Angular app scaffolded with route placeholders.

### Week 2 - Authentication flows

Backend
- [ ] Implement user registration and login endpoints.
- [ ] Add password hashing and JWT access token generation.
- [ ] Add refresh token handling and basic auth response models.
- [ ] Add role fields for future RBAC support.

Angular
- [ ] Build login and register pages with reactive forms.
- [ ] Add client-side validation and error messages.
- [ ] Store access token and refresh token safely in the frontend flow.
- [ ] Wire auth forms to the API service.

Docker and deployment learning
- [ ] Learn how environment variables are injected into containers.
- [ ] Practice restarting a single service without breaking the rest of the stack.
- [ ] Understand how exposed ports map container traffic to localhost.

Deliverable
- [ ] A user can register, log in, and stay authenticated across refreshes.
- [ ] Angular auth pages are connected to real backend endpoints.

### Week 3 - Database models and migrations

Backend
- [ ] Add PostgreSQL and SQLAlchemy setup.
- [ ] Create the `users` table and the first ORM model.
- [ ] Introduce Alembic and generate the first migration.
- [ ] Add a protected `/users/me` endpoint.

Angular
- [ ] Add an authenticated profile page that calls `/users/me`.
- [ ] Create an auth guard so protected routes redirect to login.
- [ ] Add a small user menu with sign out behavior.

Docker and deployment learning
- [ ] Learn how persistent database volumes work.
- [ ] Practice starting PostgreSQL in Docker Compose and inspecting logs.
- [ ] Understand the role of migrations in repeatable deployment.

Deliverable
- [ ] Database migrations run cleanly from scratch.
- [ ] Authenticated profile page is working in Angular.

### Week 4 - Tests and repeatable local setup

Backend
- [ ] Set up pytest and test client fixtures.
- [ ] Write tests for register, login, duplicate email, and `/users/me`.
- [ ] Verify error handling for missing and invalid tokens.
- [ ] Clean up app structure so tests are isolated and repeatable.

Angular
- [ ] Add basic UI states for loading, success, and auth failures.
- [ ] Improve form feedback for duplicate email and invalid login.
- [ ] Add a shared API error handler service.

Docker and deployment learning
- [ ] Add backend and database services to Docker Compose.
- [ ] Learn how to run tests inside a container or from the host against containers.
- [ ] Document the local bootstrap flow clearly enough for a fresh machine.

Deliverable
- [ ] Auth tests pass.
- [ ] A fresh local environment can be started with documented steps.

## Month 2 - Transactions, wallet, and async processing

### Week 5 - Transaction service foundation

Backend
- [ ] Create transaction models and database schema.
- [ ] Build `POST /transactions` and `GET /transactions` endpoints.
- [ ] Add transaction status handling and timestamps.
- [ ] Validate amount, merchant, category, and user ownership.

Angular
- [ ] Build a transaction creation form.
- [ ] Build a transaction list view with filters or sorting.
- [ ] Add empty, loading, and error states.

Docker and deployment learning
- [ ] Learn how to rebuild a single service image after code changes.
- [ ] Understand how to inspect container logs for API debugging.
- [ ] Practice using Compose to bring the stack up and down cleanly.

Deliverable
- [ ] A user can create and view transactions end to end.

### Week 6 - Wallet and reward calculation rules

Backend
- [ ] Create wallet tables and balance tracking.
- [ ] Implement cashback calculation rules by category.
- [ ] Record reward transactions and credit history.
- [ ] Add basic wallet statement queries.

Angular
- [ ] Build a wallet summary page with balance cards.
- [ ] Add a wallet history page with credits and debits.
- [ ] Show reward calculation results on transaction detail views.

Docker and deployment learning
- [ ] Learn how to separate app state from container state.
- [ ] Understand why application data belongs in PostgreSQL, not the container filesystem.
- [ ] Practice defining service dependencies in Compose.

Deliverable
- [ ] Wallet balance updates correctly after transaction processing.

### Week 7 - RabbitMQ and background workers

Backend
- [ ] Add RabbitMQ to the local stack.
- [ ] Publish transaction events to a queue.
- [ ] Create a reward worker that consumes transaction events.
- [ ] Update wallet balances asynchronously.

Angular
- [ ] Add transaction status indicators for pending and processed states.
- [ ] Show background-processing messages in the UI.
- [ ] Add a lightweight activity feed for recent events.

Docker and deployment learning
- [ ] Learn producer, consumer, and queue concepts in RabbitMQ.
- [ ] Understand retries, dead-letter queues, and worker restarts.
- [ ] Practice adding a worker container to Docker Compose.

Deliverable
- [ ] A transaction triggers asynchronous reward processing through RabbitMQ.

### Week 8 - Redemption and notifications

Backend
- [ ] Create reward redemption models and endpoints.
- [ ] Add voucher generation or redemption confirmation behavior.
- [ ] Publish notification events for reward credit and redemption success.
- [ ] Record redemption history.

Angular
- [ ] Build a redemption page with available voucher options.
- [ ] Build a redemption history view.
- [ ] Add notification center UI for success and alert messages.

Docker and deployment learning
- [ ] Learn how to wire multiple queues into one Compose stack.
- [ ] Practice making the worker and API services restart independently.
- [ ] Understand how logs help trace event-driven failures.

Deliverable
- [ ] Reward redemption works end to end and generates notifications.

## Month 3 - Analytics, security hardening, and deployment

### Week 9 - Analytics foundation

Backend
- [ ] Add analytics endpoints for transactions, cashback totals, and active users.
- [ ] Build admin-only access to summary views.
- [ ] Create efficient database queries for dashboard data.

Angular
- [ ] Build an admin dashboard shell.
- [ ] Add summary cards and simple charts for analytics.
- [ ] Restrict admin views behind role-based routing.

Docker and deployment learning
- [ ] Learn how to profile service startup and response times locally.
- [ ] Understand the role of indexes in dashboard query performance.
- [ ] Practice editing Compose without breaking the existing services.

Deliverable
- [ ] Admin analytics dashboard displays live backend data.

### Week 10 - Redis and performance work

Backend
- [ ] Add Redis caching for wallet and dashboard reads.
- [ ] Add rate limiting to login and transaction endpoints.
- [ ] Introduce cached session-like data where it makes sense.
- [ ] Document cache invalidation rules.

Angular
- [ ] Show cached dashboard data cleanly with refresh behavior.
- [ ] Add user feedback for rate-limit and retry cases.
- [ ] Improve page transitions and loading indicators.

Docker and deployment learning
- [ ] Learn Redis basics and how it fits into the stack.
- [ ] Practice adding Redis to Compose with a persistent or ephemeral strategy.
- [ ] Understand how caching changes debugging and deployment assumptions.

Deliverable
- [ ] Redis is actively used for a real performance improvement.

### Week 11 - Fraud detection and AI recommendations

Backend
- [ ] Implement rule-based fraud detection first.
- [ ] Add fraud alerts and audit-log entries.
- [ ] Build a basic recommendation engine from user history.
- [ ] Add simple ML exploration only if the core flow is stable.

Angular
- [ ] Add fraud alert views for admin users.
- [ ] Add recommendation widgets in the user experience.
- [ ] Show suspicious activity or warning states where appropriate.

Docker and deployment learning
- [ ] Learn how to isolate optional services so they do not block the core app.
- [ ] Understand how to containerize data-science scripts or worker jobs.
- [ ] Practice versioning model or rule changes safely.

Deliverable
- [ ] Fraud detection and recommendations are visible in the product flow.

### Week 12 - CI/CD, AWS, and final hardening

Backend
- [ ] Finalize tests, error handling, and configuration cleanup.
- [ ] Review migrations and seed or bootstrap behavior.
- [ ] Make sure the app is ready for production-style deployment.

Angular
- [ ] Polish the UI, fix responsive issues, and smooth navigation flows.
- [ ] Verify auth, wallet, redemption, and dashboard pages together.
- [ ] Remove temporary UI shortcuts that were only useful during development.

Docker and deployment learning
- [ ] Build and tag Docker images for backend, frontend, and workers.
- [ ] Add GitHub Actions for linting, tests, and image builds.
- [ ] Learn the deployment path to EC2, RDS, S3, and CloudWatch.
- [ ] Practice environment promotion from local to staging-like settings.

Deliverable
- [ ] A production-style demo path exists from code to container to cloud deployment.

## End-of-project checklist

- [ ] Backend APIs are modular, tested, and documented.
- [ ] Angular frontend covers the main user and admin flows.
- [ ] Docker Compose can run the full local stack.
- [ ] CI runs tests and builds automatically.
- [ ] The deployment story is clear enough to explain in an interview.
- [ ] The project history shows incremental progress by week or phase.