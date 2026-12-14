# Day 36 – Docker Project: Dockerize a Full Application

## Objective

Dockerize a real application end-to-end using Docker, Docker Compose and Docker Hub.

## Task 1: Pick Your App

I chose **CareerTrack**, a Flask and PostgreSQL application for managing job applications, interviews, offers and career progress. I chose it to practise deploying a real database-backed application rather than a simple Hello World app.

### Login Page

![CareerTrack login](Images/img1.png)

### Dashboard

![CareerTrack dashboard](Images/img2.png)

## Task 2: Write the Dockerfile

- Used a Python 3.13 Alpine base image and a multi-stage build.
- Added a `.dockerignore` file to exclude unnecessary files and secrets.
- Built and tested the application image.
- Non-root execution is a challenge requirement; verify it with the command below.

```bash
docker build -t careertrack:v1 .
docker run --rm --entrypoint id careertrack:v1
docker run -d --name careertrack -p 5000:5000 --env-file .env careertrack:v1
```


### Dockerfile instructions

| Instruction | Purpose |
|---|---|
| FROM | Selects the base image and build stages |
| WORKDIR | Sets the working directory |
| COPY | Copies application files or build artifacts |
| RUN | Installs dependencies and prepares the image |
| USER | Switches to a non-root user when configured |
| EXPOSE | Documents the application port |
| CMD | Starts the Flask application |

**Image size:** An earlier build was 96.9 MB. Verify the final published image size using `docker images ani7293a/careertrack:v1`.

## Task 3: Add Docker Compose

Configured a two-service stack with:

- Flask application on port 5000.
- PostgreSQL 16 Alpine database.
- Named volume `postgres-data` for database persistence.
- Custom bridge network `Aura-network`.
- Environment variables loaded from `.env`.
- PostgreSQL healthcheck using `pg_isready` and a healthy-service startup dependency.


```bash
docker compose up -d --build
docker compose ps
```

## Task 4: Ship It

Tagged and pushed the application image to Docker Hub.

```bash
docker login
docker tag careertrack:v1 ani7293a/careertrack:v1
docker push ani7293a/careertrack:v1
```

![Docker image push](Images/img3.png)

### Docker Hub Repository

[ani7293a/careertrack](https://hub.docker.com/r/ani7293a/careertrack)

![Public Docker Hub repository](Images/img4.png)

## Task 5: Test the Whole Flow

Updated the Compose application service to use the published image instead of building locally:

```yaml
image: ani7293a/careertrack:v1
```

Fresh deployment commands (remove only project resources):

```bash
docker compose down
docker rmi ani7293a/careertrack:v1 careertrack:v1 postgres:16-alpine
docker compose pull
docker compose up -d --no-build
docker compose ps
```

![Successful fresh deployment](Images/img5.png)

### Result

| Component | Status |
|---|---|
| CareerTrack image | Pulled successfully |
| PostgreSQL image | Pulled successfully |
| Custom network | Created |
| Named volume | Created |
| CareerTrack container | Running on port 5000 |
| PostgreSQL container | Healthy |

The published image started successfully without a local build. The screenshots confirm container startup; a post-deployment data persistence test should also be performed.

## How to Run CareerTrack

Keep `docker-compose.yml`, `.env` and `schema.sql` together if using the schema bind mount. The application source and Dockerfile are not required for the image-based deployment.

Create `.env` using the following example (adjust the database variable name to match the application):

```dotenv
SECRET_KEY=replace_with_generated_secret
POSTGRES_USER=admin
POSTGRES_PASSWORD=replace_with_password
POSTGRES_DB=careertrack
DATABASE_URL=postgresql://admin:replace_with_password@postgres:5432/careertrack
```

Generate a secret using `openssl rand -hex 32`. Use a URL-safe database password or URL-encode it in the connection string. Never commit the actual `.env` file.

```bash
docker compose pull
docker compose up -d --no-build
```

Open `http://localhost:5000` or `http://<EC2-PUBLIC-IP>:5000` when deploying on EC2. Restrict security group access to trusted IPs.

## Challenges Faced and Solutions

| Challenge | Solution |
|---|---|
| Flask container stopped due to missing SECRET_KEY | Passed environment variables at runtime using `.env` |
| Docker Hub pull failed because the latest tag was not found | Specified the published `v1` tag explicitly |
| Database startup dependency | Configured PostgreSQL healthcheck and `service_healthy` |
| Database persistence | Configured a named volume |

## Key Takeaway

Docker makes applications portable and reproducible. Multi-stage builds help optimize images, Docker Compose manages multi-container applications, and Docker Hub allows deployment without rebuilding from source.

## Submission

Place the project files, this documentation and the `Images/` directory inside `2026/day-36/`. Commit and push to the GitHub fork.

Before submission, confirm the final image size, non-root user, actual Dockerfile comments and persistence test. The exact Dockerfile was not supplied for this documentation.
