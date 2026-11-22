
# Day 29 – Introduction to Docker

## Task 1: What is Docker?

Q What is Docker? Research and write short notes on:

```

-> Docker is an open-source containerization platform used to package an application together with its code,
 runtime, libraries, and dependencies. This allows the application to run consistently across development,
 testing, and production environments.

```
Q. What is a container and why do we need it?

```text

-> A Container is a lightweight, executable package of software that includes
   code, runtime, system tools, libraries, and configurations to run an application.

### Why  We Need Containers?

- They solve the **“it works on my machine”** problem.
- They provide consistent application environments.
- They start faster and use fewer resources than virtual machines.
- They make applications easier to deploy, scale, and move.
- They isolate applications and their dependencies from one another.


         "Write Once, Run Anywhere"

```
---

Q.Containers vs Virtual Machines — what's the real difference?


| Feature | Containers | Virtual Machines |
|---|---|---|
| Virtualization | Operating-system level | Hardware level |
| Operating system | Share the host kernel | Each VM has a complete guest OS |
| Startup time | Usually seconds | Usually minutes |
| Resource usage | Lightweight | Resource-intensive |
| Image size | Usually MBs | Usually GBs |
| Portability | Highly portable | Less portable and larger |
| Isolation | Process-level isolation | Strong hardware-level isolation |

## Task 2: Install Docker

1. Install Docker on your machine (or use a cloud instance)

```text
- Installed Docker on my machine (Docker Desktop)
```

2. Verify the installation

```text
`docker --version`
```

3. Run the `hello-world` container

```text
`docker run hello-world`
```

### Observation

Docker searched for the `hello-world` image locally. Because it was not available, Docker downloaded it from Docker Hub, created a container, ran it, displayed the confirmation message, and then stopped the container.


![snapshot](Images/01-docker-install.png)

## Task 3: Run Real Containers
1. Run an **Nginx** container and access it in your browser

```text
`docker run -d -p 8080:80 --name my-nginx nginx`
```
![snapshot](Images/02-nginx-welcome-page.png)

2. Run an **Ubuntu** container in interactive mode — explore it like a mini Linux machine

```text
`docker run -it ubuntu`
we can explore: echo, ls, whoami and many commands.
```
![snapshot](Images/03-ubuntu-docker.png)

3. List all running containers

```text
`docker ps`
```
4. List all containers (including stopped ones)

```text
`docker ps -a`
```
![snapshot](Images/04-docker-ps.png)

5. Stop and remove a container

```text
`docker stop my-nginx`
`docker rm my-nginx`
```
![snapshot](Images/05-docker-stop-rm.png)

---

## Task 4: Explore
1. Run a container in **detached mode** — what's different?

```text
In detached mode:

`docker run -d nginx`
The `-d` flag starts the container in the background. It displays only container id.

In foreground:

`docker run - nginx
The Container logs & standard output (stdout) and errors (stderr) 
 stream to our screen. To stop, ctrl+c.
```

2. Give a container a custom **name**

```text
`docker run -d -p 8080:80 --name private-server nginx
```

3. Map a **port** from the container to your host

```text
`docker run -d -p 8080:80 --name private-server nginx`
```

4. Check **logs** of a running container

```bash
`docker logs private-server
```

![snapshot](Images/06-docker-logs.png)

5. Run a command **inside** a running container

```bash
`docker exec -it private-server bash`

`we can explore: ls, pwd, cat /etc/os-release
```

![snapshot](Images/07-docker-exec.png)

## Docker command cheat sheet for my own use

| Command | What it does |
|---------|--------------|
| `docker --version` | Shows the installed Docker version (verifies the installation) |
| `docker run hello-world` | Runs a test container that confirms Docker works end to end |
| `docker run nginx` | Runs Nginx in the foreground; output streams to the terminal, Ctrl+C stops it |
| `docker run -d nginx` | Runs Nginx in the background (detached) and prints only the container ID |
| `docker run -d -p 8080:80 --name my-nginx nginx` | Runs Nginx in the background, maps host port 8080 to container port 80, and names it `my-nginx` |
| `docker run -d -p 8080:80 --name private-server nginx` | Same as above with the name `private-server` |
| `docker run -it ubuntu` | Starts an Ubuntu container with an interactive shell (`-i` keeps stdin open, `-t` gives a terminal) |
| `docker ps` | Lists running containers |
| `docker ps -a` | Lists all containers, including stopped ones |
| `docker logs web-server` | Shows the output (logs) of a container |
| `docker exec -it private-server bash` | Opens a shell inside a running container |
| `docker stop my-nginx` | Stops a running container |
| `docker rm my-nginx` | Removes a stopped container |










