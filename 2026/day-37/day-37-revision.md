
# Day 37 – Docker Revision & Cheat Sheet 

## Goal

Revise and consolidate everything learned from Days 29–36 and create a Docker cheat sheet for future reference.

---

## Self-Assessment Checklist

- [x] Run containers in interactive and detached modes
- [x] List, stop and remove containers and images
- [x] Understand Docker image layers and build caching
- [x] Write a Dockerfile from scratch
- [x] Explain CMD vs ENTRYPOINT
- [x] Build and tag custom Docker images
- [x] Create and use named volumes
- [x] Work with bind mounts
- [x] Create custom networks and connect containers
- [x] Manage multi-container applications using Docker Compose
- [x] Use environment variables and `.env` files
- [x] Write multi-stage Dockerfiles
- [x] Push images to Docker Hub
- [x] Configure healthchecks and depends_on

---

## Docker Quick-Fire Questions

### 1. What is the difference between an image and a container?

- **Image:** A read-only template containing application code, dependencies and configuration.
- **Container:** An instance of an image with its own writable layer.

---

### 2. What happens to data inside a container when you remove it?

Data stored in the container's writable layer is deleted when the container is removed.

Data stored in named volumes or bind mounts can persist independently of the container.

---

### 3. How do two containers on the same custom network communicate?

Containers communicate using container names or service names through Docker's built-in DNS resolution.

---

### 4. What does `docker compose down -v` do differently from `docker compose down`?

- `docker compose down` — Removes containers and project networks but preserves volumes.
- `docker compose down -v` — Also removes associated non-external named and anonymous volumes, including their data.

---

### 5. Why are multi-stage builds useful?

Multi-stage builds separate the build environment from the runtime environment, resulting in smaller, cleaner and potentially more secure Docker images.

---

### 6. What is the difference between `COPY` and `ADD`?

- `COPY` — Copies files and directories from the build context into the image.
- `ADD` — Provides additional features such as downloading remote files and automatically extracting local tar archives.

`COPY` is preferred for normal file-copying operations.

---

### 7. What does `-p 8080:80` mean?

It maps port `8080` on the host machine to port `80` inside the container.

```text
HOST_PORT:CONTAINER_PORT
8080:80
```

---

### 8. How do you check how much disk space Docker is using?

```bash
docker system df
```

It displays disk space used by images, containers, volumes and build cache.

For more detailed information:

```bash
docker system df -v
```

---

## Docker Cheat Sheet

Created a `docker-cheatsheet.md` file containing commonly used Docker commands organized into the following categories:

- **Container Commands** — run, ps, stop, rm, exec, logs
- **Image Commands** — build, pull, push, tag, ls, rm
- **Volume Commands** — create, ls, inspect, rm
- **Network Commands** — create, ls, inspect, connect
- **Compose Commands** — up, down, ps, logs, build
- **Cleanup Commands** — prune, system df
- **Dockerfile Instructions** — FROM, RUN, COPY, WORKDIR, EXPOSE, CMD, ENTRYPOINT

📄 [View My Docker Cheat Sheet](docker-cheatsheet.md)

---

## Revisited Topics

### Topic 1: CMD vs ENTRYPOINT

Both instructions define what happens when a container starts, but they serve different purposes.

- `CMD` provides the default command or arguments, which can be overridden at runtime.
- `ENTRYPOINT` defines the main executable, which can be overridden using `--entrypoint`.

**Example:**

```dockerfile
FROM alpine

ENTRYPOINT ["echo"]

CMD ["Hello Docker"]
```

Build the image:

```bash
docker build -t demo:v1 .
```

Run the container:

```bash
docker run --rm demo:v1
```

Expected output:

```text
Hello Docker
```

Override the default arguments:

```bash
docker run --rm demo:v1 "Hello DevOps"
```

Expected output:

```text
Hello DevOps
```

**My understanding:** ENTRYPOINT defines the program to execute, while CMD can provide its default arguments.

---

### Topic 2: Bind Mounts

A bind mount connects a file or directory from the host machine directly to a container.

Changes made to the mounted files are reflected on both sides.

**Example:**

```bash
docker run --rm -v "$(pwd):/app" alpine ls /app
```

Here:

- `$(pwd)` — Current directory on the host machine.
- `/app` — Mount location inside the container.
- `alpine` — Docker image.
- `ls /app` — Lists the files inside the mounted directory.

---


