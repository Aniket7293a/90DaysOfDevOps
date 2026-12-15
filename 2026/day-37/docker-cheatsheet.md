
# Docker Cheat Sheet 

> A quick reference for commonly used Docker commands during daily DevOps work.

## Container Commands

- `docker run -it --name app alpine sh` — Run an interactive container.
- `docker run -d --name web -p 8080:80 nginx` — Run a container in detached mode.
- `docker ps` — List running containers.
- `docker ps -a` — List all containers.
- `docker stop <container>` — Stop a running container.
- `docker start <container>` — Start a stopped container.
- `docker restart <container>` — Restart a container.
- `docker rm <container>` — Remove a stopped container.
- `docker exec -it <container> sh` — Access a running container's shell.
- `docker logs -f <container>` — Follow container logs.
- `docker inspect <container>` — Display detailed container information.
- `docker stats` — Monitor container resource usage.

## Image Commands

- `docker build -t <image>:<tag> .` — Build and tag an image.
- `docker pull <image>:<tag>` — Download an image from a registry.
- `docker login` — Authenticate with Docker Hub by default.
- `docker push <username>/<image>:<tag>` — Push an image to Docker Hub.
- `docker tag <image>:<tag> <username>/<image>:<tag>` — Add another image tag.
- `docker image ls` — List local images.
- `docker image rmi <image>` — Remove a local image.
- `docker image inspect <image>` — Display image details.
- `docker history <image>` — View image layer history.

## Volume Commands

- `docker volume create <volume>` — Create a named volume.
- `docker volume ls` — List volumes.
- `docker volume inspect <volume>` — Display volume details.
- `docker volume rm <volume>` — Remove an unused volume.
- `docker run -v myvolume:/data alpine` — Mount a named volume.
- `docker run -v /host/path:/data alpine` — Mount a host directory using a bind mount.

## Network Commands

- `docker network create <network>` — Create a custom network.
- `docker network ls` — List Docker networks.
- `docker network inspect <network>` — Display network details.
- `docker network connect <network> <container>` — Connect a container to a network.
- `docker network disconnect <network> <container>` — Disconnect a container from a network.

## Docker Compose Commands

- `docker compose up -d` — Start services in detached mode.
- `docker compose up -d --build` — Build images and start services.
- `docker compose down` — Stop and remove Compose containers and project networks.
- `docker compose down -v` — Also remove associated non-external named and anonymous volumes.
- `docker compose ps` — List Compose service status.
- `docker compose logs -f` — Follow service logs.
- `docker compose build` — Build service images.
- `docker compose pull` — Pull service images.
- `docker compose restart` — Restart services.
- `docker compose config` — Validate and display the resolved Compose configuration.
- `docker compose exec <service> sh` — Access a running service container.

## Cleanup Commands

- `docker container prune` — Remove stopped containers.
- `docker image prune` — Remove dangling images.
- `docker image prune -a` — Remove all images not used by containers.
- `docker volume prune` — Remove unused anonymous local volumes.
- `docker volume prune -a` — Remove unused anonymous and named local volumes.
- `docker network prune` — Remove unused networks.
- `docker system prune` — Remove stopped containers, unused networks, dangling images and unused build cache.
- `docker system df` — Display Docker disk usage.

> Warning: Always verify resources before running cleanup commands, especially when working with persistent data.

## Dockerfile Instructions

- `FROM <image>:<tag>` — Define the base image.
- `RUN <command>` — Execute commands during image building.
- `COPY <source> <destination>` — Copy files from the build context.
- `ADD <source> <destination>` — Copy files with additional features such as local tar extraction and remote URL support.
- `WORKDIR /app` — Set the working directory.
- `EXPOSE 8080` — Document the container's listening port.
- `CMD ["executable", "arg"]` — Define the default runtime command or arguments.
- `ENTRYPOINT ["executable"]` — Define the primary runtime executable.
- `ENV KEY=value` — Set an environment variable.
- `ARG VERSION` — Define a build-time variable.
- `USER appuser` — Run subsequent instructions and the container as a specified user.
- `HEALTHCHECK` — Define how Docker checks container health.

---
