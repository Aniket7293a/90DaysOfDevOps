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

