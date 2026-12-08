# Day 32 – Docker Volumes & Networking

## Task 1: The Problem
1. Run a Postgres or MySQL container
2. Create some data inside it (a table, a few rows — anything)
3. Stop and remove the container

![snapshot](Images/img1.png)

4. Run a new one — is your data still there?

![snapshot](Images/img2.png)

Explanation:

* No, when i removed the container, the database and all its data went away with it.
-> So when containers get removed, the writable layer containing my database is also deleted.


---

## Task 2: Named Volumes
1. Create a named volume
2. Run the same database container, but this time **attach the volume** to it
3. Add some data, stop and remove the container
4. Run a brand new container with the **same volume**
5. Is the data still there?


![snapshot](Images/img3.png)

![snapshot](Images/img4.png)


```bash
`docker volume ls` - lists all volumes on my system with their driver and name.

`docker volume inspect <volume-name>` - shows detailed info about a specific volume: driver,
mountpoint on host, labels, and which containers use it.
```
---

## Task 3: Bind Mounts
1. Create a folder on your host machine with an `index.html` file

![snapshot](Images/img5.png)

2. Run an Nginx container and **bind mount** your folder to the Nginx web directory

3. Access the page in your browser

![snapshot](Images/img6.png)

5. Edit the `index.html` on your host — refresh the browser

![snapshot](Images/img7.png)

Write in your notes: What is the difference between a named volume and a bind mount?

```text
`Named Volume - Docker manages the storage location (usually /var/lib/docker/volumes/)
which is portable across machines, easier to backup.

`Bind Mount - We specify the exact host directory which gives us direct access to files on our
machine, better for development but tied to that specific host.
```
* Takeaway: Named volumes are more secure because Docker manages them in a controlled location
with proper permissions, isolating container data from the rest of your filesystem. 
---

## Task 5: Custom Networks
1. Create a custom bridge network called `my-app-net`
2. Run two containers on `my-app-net`

![snapshot](Images/img11.png)

3. Can they ping each other by **name** now? **YES**

![snapshot](Images/img12.png)

4. Write in your notes: Why does custom networking allow name-based communication but the default bridge doesn't?

Explaination:
```text
Custom networks have an embedded DNS server that resolves container names to IPs whereas,
the default bridge doesn't, so containers can only communicate by hardcoded IP addresses.
```

---

## Task 6: Put It Together
1. Create a custom network
2. Run a database container (MySQL/Postgres) on that network with a volume for data

![snapshot](Images/img13.png)

4. Run an app container (use any image) on the same network
5. Verify the app container can reach the database by container name

![snapshot](Images/img14.png)


Explanation:

* Both can reach and communicate with each other.
because both containers share the custom `Aura-network` network, which runs Docker's embedded DNS.


> **Note:** The `ping` utility is not installed by default in many Docker images, such as Nginx and PostgreSQL. To test network connectivity between containers, install it inside the container using the following commands (for Debian-based images):

```bash
apt-get update
apt-get install iputils-ping -y
```

