# Day 34 – Docker Compose: Real-World Multi-Container Apps

### Task 1: Build Your Own App Stack
Create a `docker-compose.yml` for a 3-service stack:
- A **web app** (use Python Flask, Node.js, or any language you know)
- A **database** (Postgres or MySQL)
- A **cache** (Redis)

Write a simple Dockerfile for the web app. The app doesn't need to be complex — even a "Hello World" that connects to the database is enough.

[View my Dockerfile](app-stack/docker-compose.yml)

![snapshot](Images/img1.png)

![snapshot](Images/img2.png)

---
### Task 2: depends_on & Healthchecks
1. Add `depends_on` to your compose file so the app starts **after** the database
2. Add a **healthcheck** on the database service
3. Use `depends_on` with `condition: service_healthy` so the app waits for the database to be truly ready, not just started

**Test:** Bring everything down and up — does the app wait for the DB?

![snapshot](Images/img3.png)

Explanation:
```text
Yes. After docker compose down and up, db started first and web only started after db passed
its healthcheck ((healthy) in docker compose ps).
-> depends_on alone only waits for the container to start.
-> With condition: service_healthy, it waits until Postgres actually accepts connections.
```
---
