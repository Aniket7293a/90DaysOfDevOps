# Day 35 – Multi-Stage Builds & Docker Hub

Today's challenge focused on building optimized Docker images using
multi-stage builds, publishing images to Docker Hub, and implementing
Docker image optimization and security best practices.

---

## Task 1: The Problem with Large Images

1. Create a simple Node.js application.
2. Write a Dockerfile that builds and runs the application in a
   **single stage**.
3. Build the Docker image and check its size.

### Implementation

Created a simple web application using Node.js and Express,
running on port 3000.

![snapshot](Images/img1.png)

### Run the Application

```bash
docker run -d -p 3000:3000 --name single-node-app single-node-img
```

Verify the running container:

```bash
docker ps
```

### Observation

The single-stage image (`single-node-img:latest`) had:

- Disk usage: **1.64 GB**
- Content size: **412 MB**

A single-stage build can include unnecessary packages, dependencies,
and tools that are not required during runtime.

---

## Task 2: Multi-Stage Build

1. Rewrite the Dockerfile using a **multi-stage build**.
   - Stage 1: Prepare the application and install dependencies.
   - Stage 2: Copy the required files into a minimal runtime image.
2. Build the optimized image and check its size.
3. Compare the single-stage and multi-stage image sizes.

### Command

```bash
docker images single-node-img && docker images multi-node-img
```

![snapshot](Images/img2.webp)

### Image Size Comparison

| Metric | Single-Stage | Multi-Stage |
|--------|--------------|-------------|
| Image Name | `single-node-img:latest` | `multi-node-img:latest` |
| Disk Usage | 1.64 GB | 239 MB |
| Content Size | 412 MB | 61.5 MB |

### Optimization Results

- Disk usage reduced from **1.64 GB to 239 MB**.
- Disk usage reduction: **85.43%**.
- Content size reduced from **412 MB to 61.5 MB**.
- Content size reduction: **85.07%**.

### Why is the Multi-Stage Image Smaller?

- The final image does not contain the entire builder environment.
- Unnecessary build tools and packages are excluded.
- Only essential application files and required dependencies are copied.
- A lightweight runtime base image reduces the overall image size.

---

## Task 3: Push to Docker Hub

Docker Hub is a container registry used to store, distribute,
and share Docker images.

### Step 1: Log in to Docker Hub

```bash
docker login
```

### Step 2: Tag the Docker Image

```bash
docker tag single-node-img:latest ani7293a/single-node-img:latest
```

### Step 3: Push the Image

```bash
docker push ani7293a/single-node-img:latest
```

![snapshot](Images/img3.webp)

### Step 4: Remove the Local Image

Initially, Docker returned a conflict error because the same image
was referenced by multiple repository tags.

Removed the image using:

```bash
docker rmi -f 0247a9fa14e3
```

### Step 5: Pull the Image from Docker Hub

```bash
docker pull ani7293a/single-node-img
```

Verify the downloaded image:

```bash
docker images
```

![snapshot](Images/img4.webp)

### Observation

Successfully pushed the single-stage Docker image to Docker Hub
and verified it by removing the local image and pulling it again.

**Docker Hub Repository:**

[ani7293a/single-node-img](https://hub.docker.com/r/ani7293a/single-node-img)

---

## Task 4: Docker Hub Repository

1. Open Docker Hub and verify the published image.
2. Add a description to the repository.
3. Explore the **Tags** section to understand image versioning.

### Repository Description

A simple Node.js and Express web application built for practicing
Docker single-node Dockerfiles.

![snapshot](Images/img5.webp)

### Available Image Tags

- `latest`
- `v2`
- `v3.1`

### Push a Specific Version

```bash
docker push ani7293a/single-node-img:v2
```

![snapshot](Images/img6.webp)

### Pull a Specific Tag

```bash
docker pull ani7293a/single-node-img:v2
```

### Pull the Default Tag

```bash
docker pull ani7293a/single-node-img
```

### Specific Tag vs Latest Tag

| Specific Tag | Latest Tag |
|--------------|------------|
| Pulls the image associated with a particular tag | Pulls the image associated with `latest` |
| Useful for version management | Used by default when no tag is specified |
| Helps maintain consistent deployments | May point to different versions over time |
| Preferred for controlled deployments | Does not guarantee the newest version |

### Observation

Docker tags help manage different versions of an application.

The `latest` tag does not necessarily represent the newest version.
It represents whichever image has been assigned that tag.

---

## Task 5: Image Best Practices

Explored Docker image optimization and security best practices
to build smaller and more secure container images.

![snapshot](Images/img7.webp)

### 1. Use a Minimal Base Image

Compared the standard Node.js image with its Alpine-based version.

| Base Image | Disk Usage | Content Size |
|------------|------------|--------------|
| `node:22` | 1.64 GB | 425 MB |
| `node:22-alpine` | 240 MB | 61.9 MB |

**Disk usage reduction: Approximately 85.37%.**

Minimal base images help reduce:

- Overall image size.
- Image download time.
- Unnecessary packages.
- Potential security attack surface.

### 2. Run Containers as a Non-Root User

Added the following instruction to the Dockerfile:

```dockerfile
USER node
```

This allows the application to run as the non-root `node` user
instead of the root user, improving container security.

### 3. Combine RUN Instructions

Combine related commands into a single `RUN` instruction where
appropriate to reduce unnecessary layers.

Example:

```dockerfile
RUN npm ci --omit=dev && npm cache clean --force
```

### 4. Use Specific Image Tags

Used a specific Node.js version instead of relying on `latest`.

```dockerfile
FROM node:22
```

Using version-specific tags helps improve deployment consistency.

### Build the Updated Image

```bash
docker build -t single-node-app:v4 .
```

![snapshot](Images/img8.webp)

### Run and Verify the Updated Image

```bash
docker run -d -p 3000:3000 --name single-node-app single-node-app:v4
```

```bash
docker ps
docker images
```

![snapshot](Images/img9.webp)

### Observation

The application successfully started using the updated Docker image.

Adding the `USER node` instruction improved container security,
but the image size remained approximately **1.64 GB** because
the same base image was still being used.

---

## Final Image Optimization Results

Compared the images before and after optimization.

### Command

```bash
docker images | grep node_app
```

![snapshot](Images/img10.webp)

| Metric | Before Optimization | After Optimization |
|--------|---------------------|--------------------|
| Image Name | `node_app:before` | `node_app:after` |
| Disk Usage | 1.64 GB | 239 MB |
| Content Size | 412 MB | 61.5 MB |

### Final Results

- Disk usage difference: **1.401 GB**
- Disk usage reduction: **85.43%**
- Content size difference: **350.5 MB**
- Content size reduction: **85.07%**

---

## Why Use Two Stages?

### Stage 1: Builder Stage

The first stage prepares the application and installs the
required dependencies.

```text
Base Image + Node.js + npm + Dependencies + Application Files
```

### Stage 2: Runtime Stage

The second stage uses a lightweight runtime image and contains
only the files required to run the application.

```text
Minimal Runtime Image + Application Files + Required Dependencies
```

The final image does not contain the entire builder environment
or unnecessary build tools.

---

## Docker Image Best Practices Summary

| Best Practice | Benefit |
|---------------|---------|
| Minimal base image | Reduces overall image size |
| Multi-stage build | Separates build and runtime environments |
| Non-root user | Improves container security |
| Production dependencies | Avoids unnecessary development dependencies |
| Specific image tags | Improves deployment consistency |
| Combining RUN commands | Reduces unnecessary image layers |
| Docker Hub | Simplifies image distribution |
| Image versioning | Helps manage different application versions |

---

## Key Takeaways

- Understood the difference between single-stage and multi-stage builds.
- Reduced Docker image disk usage from **1.64 GB to 239 MB**.
- Achieved approximately **85.43% image size reduction**.
- Compared standard Node.js and Alpine-based images.
- Successfully tagged, pushed, and pulled images using Docker Hub.
- Explored Docker image tags and version management.
- Configured a container to run as a non-root user.
- Learned how to build smaller, more efficient, and more secure images.

---

## Conclusion

Multi-stage builds help create lightweight and efficient Docker
images by separating the build environment from the runtime environment.

Docker Hub simplifies image distribution, while image optimization
and security best practices help improve container deployments.

**Day 35/90 Completed**

#90DaysOfDevOps #Docker #DockerHub #MultiStageBuild #DevOps
