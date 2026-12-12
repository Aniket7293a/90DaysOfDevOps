# Day 34 – Docker Compose: Real-World Multi-Container Apps

Today I practiced managing a multi-container application using Docker Compose, with Flask, PostgreSQL, and Redis.

---

### Task 1: Build Your Own App Stack

Create a `docker-compose.yml` for a 3-service stack:

- **Web app (Flask):** Handles application requests.
- **Database (PostgreSQL):** Stores persistent application data.
- **Cache (Redis):** Stores data in memory for fast access.

Create a simple Dockerfile for the web application. Docker Compose can build the application image and manage all three services together.

[View my Docker Compose file](app-stack/docker-compose.yml)

![snapshot](Images/img1.png)

![snapshot](Images/img2.png)

#### Example: Application configuration

```yaml
services:
  postgres:
    container_name: "postgres-db"
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: "admin"
      POSTGRES_PASSWORD: "admin"
      POSTGRES_DB: "admin"
  redis:
    container_name: "redis-cache"
    image: redis:7-alpine
    expose:
      - "6379"
  web:
    container_name: "flask-app"
    build: ./web
    environment:
      DB_HOST: "postgres"
      DB_PORT: 5432
      DB_USER: "admin"
      DB_PASSWORD: "admin"
      DB_NAME: "admin"
      REDIS_HOST: "redis"
      REDIS_PORT: 6379
    ports:
      - "5000:5000"
```

This is a simplified excerpt of my Compose file. The remaining settings are explained in the following tasks.

- `DB_HOST: postgres` and `REDIS_HOST: redis` use service names instead of IP addresses.
- `5000:5000` maps host port 5000 to Flask's container port 5000.
- `expose: 6379` documents Redis's internal port without publishing it to the host. Services on the same network can access it even without `expose`.
- The `admin` credentials are for local practice only; use secure secrets for production.

#### Explanation

Instead of running each container separately, we can start the entire stack using:

```bash
docker compose up -d
```

The `-d` flag runs the containers in the background. Services on the same Compose network can communicate using their service names.

---

### Task 2: `depends_on` & Healthchecks

1. Add `depends_on` so the web application starts after the database.
2. Add a healthcheck to the database service.
3. Use `condition: service_healthy` to wait until the database is ready.

**Test:** Bring everything down and up — does the app wait for the database?

![snapshot](Images/img3.png)

#### Explanation

Yes. In my test, the database started first, and the web application started after PostgreSQL passed its healthcheck.

- `depends_on` controls the startup order, but by itself does not guarantee that the database is ready.
- A healthcheck checks whether a service is working as expected.
- `condition: service_healthy` makes Compose wait until the dependency passes its healthcheck.

Example healthcheck for PostgreSQL:

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
  interval: 10s
  timeout: 5s
  retries: 5
  start_period: 10s
```

`pg_isready` checks whether PostgreSQL is accepting connections. The double dollar sign (`$$`) allows the variables to be expanded inside the container rather than by Compose.

- `interval: 10s`: checks health every 10 seconds during normal operation.
- `timeout: 5s`: allows each check up to 5 seconds.
- `retries: 5`: marks the container unhealthy after five consecutive counted failures.
- `start_period: 10s`: gives PostgreSQL time to initialize before failures normally count.

Example dependency configuration for the web service:

```yaml
depends_on:
  postgres:
    condition: service_healthy
```

This helps prevent the web application from attempting to connect before PostgreSQL is ready. My configuration waits for PostgreSQL, but does not explicitly wait for Redis readiness.

---

### Task 3: Restart Policies

Restart policies tell Docker what to do when a container exits.

1. Add `restart: always` to the database service.
2. Manually kill the database container and observe whether it restarts.

```bash
docker kill stackpulse-app-db-1
```

![snapshot](Images/img4.png)

#### With `restart: always`

**Observed result:** The database container remained exited, with `RestartCount=0`.

The `always` policy normally restarts a container regardless of its exit code. However, Docker can suppress automatic restarts when a container is deliberately stopped through the CLI. A manually stopped container using this policy can start again when the Docker daemon restarts or when it is started manually.

3. Try `restart: on-failure` — how is it different?

**Observed result:** The container did not restart after `docker kill` in my test.

![snapshot](Images/img5.png)

![snapshot](Images/img6.png)

#### Explanation

My final PostgreSQL service uses:

```yaml
restart: on-failure
```

The `on-failure` policy normally restarts a container when its main process exits with a non-zero exit code. It does not restart a container after a successful exit (code 0).

A deliberate CLI kill is not necessarily equivalent to an unexpected application crash for restart-policy testing. Docker can suppress restarts following manual intervention. The exact cause of the observed result was not independently verified.

4. When would I use each restart policy?

| Restart policy | When to use it |
| --- | --- |
| `always` | Long-running services such as databases, web servers, and workers that should normally remain available. |
| `on-failure` | Applications or jobs that should be retried only after an unsuccessful exit. |

Example with a retry limit:

```yaml
restart: "on-failure:5"
```

This allows up to five restart attempts after failures. Unlike `always`, `on-failure` does not restart containers simply because the Docker daemon restarts.

---

### Task 4: Custom Dockerfiles in Compose

1. Instead of using a pre-built image, use `build:` in the Compose file to build the application from a Dockerfile.
2. Make a code change in the application.
3. Rebuild and restart with one command.

![snapshot](Images/img7.png)
![snapshot](Images/img8.png)

#### Explanation

The `image:` instruction tells Compose to use an existing image, while `build:` tells Compose to build an image from source.

Example:

```yaml
build: ./web
```

Docker Compose uses the `web` directory as the build context and looks for a Dockerfile there by default.

After making changes to the application, run:

```bash
docker compose up -d --build
```

- `up` creates and starts the services.
- `-d` runs the services in the background.
- `--build` builds the application image before starting the services. Docker can reuse cached build layers.

Compose recreates containers when necessary to use the updated image.

---

### Task 5: Named Networks & Volumes

1. Define explicit networks instead of relying on the default network.
2. Define named volumes for database data.
3. Add labels to services for better organization.

![snapshot](Images/img9.png)

![snapshot](Images/img10.png)

![snapshot](Images/img11.png)

#### Named Networks

Each of my three services joins the same network:

```yaml
networks:
  - Aura-network
```

At the top level of the Compose file, I define the network:

```yaml
networks:
  Aura-network:
    driver: bridge
```

The bridge network allows Flask to communicate with PostgreSQL using `postgres:5432` and Redis using `redis:6379`. Compose normally prefixes the actual network name with the project name.

#### Named Volumes

Inside the PostgreSQL service:

```yaml
volumes:
  - postgres-data:/var/lib/postgresql/data
```

At the top level:

```yaml
volumes:
  postgres-data:
    name: docker-compose-Aura-volume
```

`postgres-data` is the Compose volume key, while `docker-compose-Aura-volume` is the actual Docker volume name. PostgreSQL stores its data in this volume so it can survive container removal and recreation. Avoid `docker compose down -v` if you want to retain the data.

#### Labels

My services currently use these labels:

```yaml
labels:
  com.example.stack: docker-demo
  com.example.service: database
```

Labels are metadata used to identify and filter containers. For example:

```bash
docker ps --filter label=com.example.stack=docker-demo
```

All three services currently have the `database` service label. For better organization, I could use `database` for PostgreSQL, `cache` for Redis, and `web` for Flask.

---

### Task 6: Scaling (Bonus)

1. Scale the web application to 3 replicas.
2. Observe what happens and understand why scaling fails.

```bash
docker compose up -d --scale web=3
```

![snapshot](Images/img12.png)

#### Why does scaling fail?

- **Fixed container name:** `container_name: "flask-app"` prevents multiple containers from using the same name.
- **Fixed port mapping:** `"5000:5000"` causes a conflict because multiple containers cannot use the same host port.

#### Solution

Remove `container_name` and change the port mapping to:

```yaml
ports:
  - "5000"
```

Docker will automatically assign a different host port to each replica.

**Note:** In real-world applications, load balancers like Nginx or Traefik are used to distribute traffic across multiple replicas.

---

### Key Takeaways

- **Docker Compose** simplifies managing multi-container applications using a single YAML file.
- **`depends_on`** controls the startup order of services.
- **Healthchecks** verify whether a service is ready to accept connections.
- **`condition: service_healthy`** ensures the application waits until the database is healthy.
- **Restart policies** control how containers restart after stopping or failing.
- **`build:`** allows Docker Compose to build custom images using Dockerfiles.
- **Named networks** enable communication between containers using service names.
- **Named volumes** ensure data persistence even after containers are removed.
- **Labels** help organize, identify, and filter Docker resources.
- **Scaling** allows multiple replicas of a service to handle increased workloads.
- **Fixed container names and host ports** prevent simple service scaling.
- **Load balancers** distribute incoming traffic across multiple application replicas.
