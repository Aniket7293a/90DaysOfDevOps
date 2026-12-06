
# Day 31 – Dockerfile: Building Custom Docker Images

## Task 1: Creating My First Docker Image

1. Create a directory named `my-first-image`.
2. Create a `Dockerfile` inside the directory with the following requirements:
   - Use `ubuntu` as the base image.
   - Install the `curl` package.
   - Configure the default command to display `"Hello from my custom image!"`.
3. Build the Docker image with the tag `my-ubuntu:v1`.
4. Launch a container using the newly built image.

**Verification:** Running the container should display the configured message in the terminal.

[View my Dockerfile](my-first-image/Dockerfile)

![snapshot](Images/img1.png)

---

## Task 2: Understanding Dockerfile Instructions

Create a Dockerfile using the following essential instructions:

- `FROM` — Specifies the base image for the application.
- `RUN` — Executes commands during the image-building process.
- `COPY` — Copies files from the build context into the image.
- `WORKDIR` — Defines the working directory inside the container.
- `EXPOSE` — Documents the port used by the application.
- `CMD` — Defines the default command executed when the container starts.

Build and run the image to understand how these instructions work together.

[View my Dockerfile](Todo-app/Dockerfile)

![snapshot](Images/img2.png)

---

## Task 3: Difference Between CMD and ENTRYPOINT

1. Build an image using `CMD ["echo", "hello"]`. Run the container with and without a custom command.
2. Build another image using `ENTRYPOINT ["echo"]`. Run the container with and without additional arguments.
3. Understand when to choose `CMD` or `ENTRYPOINT`.

### My Understanding

- `CMD` provides a default command that can be overridden while starting a container. For example, `npm start` in my Todo application.
- `ENTRYPOINT` defines the main executable of a container. Arguments provided after the image name are passed to that executable by default.

![snapshot](Images/img3.png)

---

## Task 4: Containerizing a Static Web Application

1. Create a basic static webpage using an `index.html` file.
2. Write a Dockerfile that:
   - Uses `nginx:alpine` as the base image.
   - Copies the HTML file into the default Nginx web directory.
3. Build the image and assign the tag `my-website:v1`.
4. Start the container with port mapping and open the webpage in a browser.

[View my Dockerfile](nginx-web-page/Dockerfile)

![snapshot](Images/img4.png)

---

## Task 5: Excluding Unnecessary Files Using .dockerignore

1. Create a `.dockerignore` file inside the project directory.
2. Specify the files and directories that should be excluded.
3. Build the Docker image and verify that the excluded files are not copied into the image.

### Why Do We Need .dockerignore?

The `.dockerignore` file prevents unwanted files and directories from being sent as part of the Docker build context.

It helps improve build performance, avoids copying unnecessary files, and reduces the risk of including sensitive information inside the image.

### .dockerignore Configuration

```dockerignore
node_modules
.git
*.md
.env
```

---

## Task 6: Optimizing Docker Image Builds

1. Build a Docker image and modify a line before rebuilding it.
2. Observe how Docker reuses previously cached layers.
3. Arrange Dockerfile instructions so that frequently modified files are copied later.

### Why Does Layer Order Matter?

Docker processes Dockerfile instructions in sequence and attempts to reuse cached layers whenever possible.

When an instruction or its relevant input changes, the cache for that step is invalidated. The following build steps generally need to be executed again.

### Unoptimized Dockerfile

```dockerfile
FROM node
WORKDIR /app
COPY . .
RUN npm install
RUN npm run build
```

### Problem

Since all application files are copied before installing dependencies, even a small modification to the source code can invalidate the dependency installation layer.

As a result, Docker runs `npm install` again, even when the dependencies remain unchanged.

### Optimized Dockerfile

```dockerfile
FROM node
WORKDIR /app
COPY package.json ./
RUN npm install
COPY . .
RUN npm run build
```

### Explanation

By copying the dependency configuration before the application source code, Docker can reuse the dependency installation layer when the dependencies remain unchanged.

When the source code is modified, only the source-copying and subsequent build steps need to be executed again.

### Key Takeaway

Place time-consuming and rarely changing instructions near the beginning of the Dockerfile, while keeping frequently changing instructions towards the end to maximize cache utilization and reduce build time.

---
