
# Day 30 – Docker Images & Container Lifecycle

Today, I explored Docker images, image layers, container lifecycle, 
and different commands used to manage and troubleshoot Docker containers.

The main objective was to understand how Docker manages images and 
containers throughout their lifecycle.

---

## Task 1: Docker Images

### 1. Pull images from Docker Hub

Pull the `nginx`, `ubuntu`, and `alpine` images.

```bash
docker pull nginx
docker pull ubuntu
docker pull alpine
```

General syntax:

```bash
docker pull <image-name>
```

### 2. List all available images and observe their sizes

```bash
docker images
```

![Docker Images](Images/img1.png)

### 3. Compare Ubuntu and Alpine images

Alpine is significantly smaller than Ubuntu because it is designed
to be a lightweight Linux distribution.

| Feature | Ubuntu | Alpine |
|---|---|---|
| C Library | glibc | musl |
| System Utilities | GNU utilities | BusyBox |
| Package Manager | apt | apk |
| Image Size | Relatively larger | Relatively smaller |
| Compatibility | Broad compatibility | Some compatibility limitations |

Alpine contains a lightweight C library (musl) and essential
system utilities provided by BusyBox.

Ubuntu uses glibc and includes a broader set of system tools
and libraries, which contributes to its larger image size.

### 4. Inspect a Docker image

```bash
docker image inspect alpine
```

The `docker image inspect` command provides detailed information
about an image in JSON format.


**Information observed:**

- **Image ID:**  
  `sha256:69447917796609cfd4bc55d0e4989e311549510ca3c5ee4eb768e25dce5f78bc`

- **Image Configuration:** Includes Env, Cmd, and WorkingDir.

- **Environment Variables:**  
  `PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin`

- **Architecture:** amd64

- **Operating System:** Linux

- **Entrypoint:** Not set, because Alpine does not define an
  entrypoint by default.

- **Default Command:** `/bin/sh`

- **Exposed Ports:** None

- **Filesystem Layers:** 1 layer  
  `sha256:f06a042ab2cdded37f93960b6115f8f9353d0fdb3648c09731744a180e847cd7`

- **Last Tag Time:** 2026-12-05T11:42:18.372724623Z

- **Creation Time:** 2026-12-04T01:25:37.117036296Z

### 5. Remove an image that is no longer needed

```bash
docker rmi <image-name>
```

This command removes a Docker image from the local machine.

Before removing an image, ensure that it is no longer required
by any container.

---

## Task 2: Docker Image Layers

### 1. View the image history

```bash
docker image history nginx
```

This command displays the build history of the Nginx image,
including instructions, sizes, and creation information.

### 2. Observe the image layers

![Docker Image History](Images/img2.png)

Some entries have a specific size, while others show `0B`.

Instructions that modify the filesystem can create filesystem
layers, whereas metadata instructions such as `CMD`, `ENV`,
and `EXPOSE` generally do not add filesystem data.

### 3. Why does Docker use layers?

Docker uses layers for three important reasons:

#### Reusability Across Images

If we build two Python applications using the same Python base
image, both images can share the same base layers.

Benefits:

- Saves disk space.
- Reduces network bandwidth usage.
- Improves build efficiency.

#### Incremental Builds

Docker caches previously built layers.

When a Dockerfile instruction changes, Docker generally rebuilds
the affected build step and subsequent dependent steps.

Unchanged earlier steps can be reused from the cache, making
the build process faster.

#### Efficient Container Execution

When a container is created, Docker uses the existing read-only
image layers and adds a writable container layer on top.

```text
+----------------------------+
| Writable Container Layer   |
+----------------------------+
| Application Layer          |
+----------------------------+
| Dependencies Layer         |
+----------------------------+
| Base Image Layer           |
+----------------------------+
```

This allows multiple containers to use the same image layers
while maintaining their own independent writable layers.

---

## Task 3: Docker Container Lifecycle

A Docker container goes through different states, from its
creation to its removal.

### Container Lifecycle Commands

| Operation | Command | Container State |
|---|---|---|
| Create | `docker create --name lifecycle-demo nginx` | Created |
| Start | `docker start lifecycle-demo` | Running |
| Pause | `docker pause lifecycle-demo` | Paused |
| Unpause | `docker unpause lifecycle-demo` | Running |
| Stop | `docker stop lifecycle-demo` | Exited |
| Restart | `docker restart lifecycle-demo` | Running |
| Kill | `docker kill lifecycle-demo` | Exited |
| Remove | `docker rm lifecycle-demo` | Removed |

After each operation, check the container status using:

```bash
docker ps -a
```

![Docker Container Lifecycle](Images/img3.png)

### Stop vs Kill

- `docker stop` requests a graceful shutdown and forcefully
  terminates the container if it does not stop within the timeout.
- `docker kill` sends a signal to the container's main process.
  By default, it sends SIGKILL for immediate termination.

---

## Task 4: Working with Running Containers

### 1. Run an Nginx container in detached mode

```bash
docker run -d -p 8080:80 nginx
```

Command explanation:

- `-d` — Runs the container in the background.
- `-p` — Publishes a container port on the host machine.
- `8080` — Host machine port.
- `80` — Container port.
- `nginx` — Docker image name.

The Nginx application can be accessed at:

http://localhost:8080

![Running Nginx Container](Images/img4.png)

### 2. View container logs

```bash
docker logs <container-id>
```

This command displays the logs captured from the container's
standard output and standard error.

![Docker Container Logs](Images/img5.png)

### 3. View real-time logs

```bash
docker logs -f <container-id>
```

The `-f` flag stands for follow. It continuously displays new
logs as they are generated.

Press `Ctrl + C` to exit follow mode without stopping the container.

![Real-Time Container Logs](Images/img6.png)

### 4. Access a running container

```bash
docker exec -it 0592b7 bash
```

Command explanation:

- `exec` — Executes a command inside a running container.
- `-i` — Keeps standard input open.
- `-t` — Allocates a pseudo-terminal.
- `0592b7` — Container ID.
- `bash` — Opens a Bash shell inside the container.

If Bash is unavailable, use `sh` instead.

![Accessing Container Filesystem](Images/img7.png)

### 5. Execute commands without entering the container

List the contents of the Nginx HTML directory:

```bash
docker exec 0592b7 ls /usr/share/nginx/html/
```

Read the contents of the welcome.txt file:

```bash
docker exec 0592b7 cat /usr/share/nginx/html/welcome.txt
```

These commands allow us to interact with a running container
without opening an interactive shell.

![Executing Commands Inside Container](Images/img8.png)

### 6. Inspect a container

```bash
docker inspect <container-id>
```

This command provides detailed information about a container,
including:

- Container ID and name
- Container state
- IP address
- Port mappings
- Network configuration
- Volume and bind mounts
- Environment variables
- Container configuration

This information is useful for troubleshooting and debugging.

---

## Task 5: Docker Cleanup

Docker images, containers, and build cache can consume disk space
over time. Regular cleanup helps manage Docker resources efficiently.

### 1. Stop all running containers

```bash
docker stop $(docker ps -q)
```

Here, `docker ps -q` returns the IDs of all running containers,
which are passed to the `docker stop` command.

### 2. Remove all stopped containers

```bash
docker container prune
```

This command removes all stopped containers.

For broader Docker cleanup, we can also use:

```bash
docker system prune
```

This removes:

- Stopped containers
- Unused networks
- Dangling images
- Unused build cache

![Docker System Cleanup](Images/img9.png)

### 3. Remove unused Docker images

Remove dangling images:

```bash
docker image prune
```

Dangling images are untagged images that are not referenced
by any container.

Remove all images that are not associated with any container:

```bash
docker image prune -a
```

The `-a` flag stands for all.

![Docker Image Cleanup](Images/img10.png)

> **Note:** Always review your Docker resources before running
> prune commands, as they permanently remove the selected resources.

### 4. Check Docker disk space usage

```bash
docker system df
```

This command displays disk space usage for:

- Images
- Containers
- Local volumes
- Build cache

For more detailed information:

```bash
docker system df -v
```

![Docker Disk Space Usage](Images/img11.png)

---

## Key Takeaways

- Understanding Docker images and their internal configuration.
- Understanding the difference between Ubuntu and Alpine images.
- Learning how Docker image layers improve storage and build efficiency.
- Understanding the complete lifecycle of a Docker container.
- Working with running containers using logs, exec, and inspect.
- Understanding the difference between graceful and forceful shutdown.
- Managing Docker resources and disk space using cleanup commands.

---

## Conclusion

Day 30 helped me strengthen my understanding of Docker images
and container management.

Working with different container states, inspecting configurations,
viewing logs, and managing unused resources helped me understand
how Docker containers are managed and troubleshooted in practice.

Another step forward in my #90DaysOfDevOps journey.

---

**#90DaysOfDevOps #Docker #DevOps #LearningInPublic**
