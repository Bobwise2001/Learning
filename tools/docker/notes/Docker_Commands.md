Start Time: 2026/12/6
Author: Bobwise
Description: My note while learning docker, by the course: https://kodekloud.com/courses/docker-for-the-absolute-beginner/

# Docker Commands
### Basic Manipulation
```
docker run xxx
``` 
run a container, using the corresponding image called xxx

```
docker ps
```
show the running process status

```
docker ps -a
```
show the whole process status

```
docker stop xxx
```
stop a running container

```
docker rm xxx: remove a container
```
whether it's running or stopped

```
docker images
```
show the existing images on the host

```
docker rmi xxx
```
remove a certain image(be sure that no container is running off that image, any running/stopped container must be removed)

```
docker pull xxx
```
download an image without running it

```
docker exec container_id cmd
```
run cmd on a running container(e.g. print contents of files, change configurations...)

```
docker run -d xxx
```
run a container in detached mode(the container will keep running in the backround and we can get back to the prompt)

```
docker attach container_id
```
attach back to a container

```
docker rm -f $(docker ps -aq)
```
delete all existing containers
f: remove running containers by force
$(): command substitution(in Bash)
q: only output container IDs

```
docker start xxx
```
rerun a stopped container in the background

```
docker system prune
```
clean out all stopped containers, all networks not used by at least one containers, all dangling images, unused build cache

### Image Tags
```
docker run redis:7.4
```
'7.4' after the colum is an image tag, indicating the image version.

```
docker run redis
```
with no version specified, use default tag: latest

**Note:** we can check available tags on Docker Hub
**Note:** ':latest' is a moving/dynamic tag. In production, we shall specify a Pinned Tag, e.g. ':7.4-alpine'

### Interactive Mode
```
-i 
```
interact with container(for piping data, STDIN in, no TTY)
```
-t option
```
attach to the pseudo-terminal(for fancy and formated output, TTY, no STDIN in)

### Port Mapping
A docker container is auto assigned with an inner IP, with which only users inside the docker host can visit. For users outside the docker host, we need to visit the docker host and map the docker host port to docker container port.

```
docker run -p 80:5000 kodekloud/webapp
```
run a webapp, mapping docker host port 80 to container port 5000(use -p parameter to map port)

### Data Persistence
##### Volumes
```
docker run mysql
```
we run a MySQL container. When databases and tables are created, the data files are stored in /var/Lib/mysql inside the container.

```
docker stop mysql
docker rm mysql
```
when we remove mysql container, all data inside the container are gone.
##### Directory mapping
**-v short syntax:**
```
docker run -v /opt/datadir:/var/lib/mysql mysql
```
 map a directory on the docker host(/opt/datadir) to a directory on the container(/var/lib/mysql)

**-mount explicit syntax(for complex setups):**
```
docker run --mount type=bind,source=/opt/datadir,target=/var/lib/mysql mysql
```

**Reminder:** a docker container has its own isolated file system

### Inspect and log
```
docker inspect blissful_hopper
```
returns all the details of the container 'blissful_hopper' in JSON format.

```
docker logs xxx
```
returns the log of container xxx

# Explanation & Notification
<u>**Caveat: If you are pulling a lot, log in first!!**</u>

<u>**Note: Containers are not meant to run an OS, they're meant to run a specific task or process. A container exists when the process inside it crashes or is stopped**</u>

Docker CLI: Docker Command Line Interface
### About interaction
TTY: TTY originally stands for Teletypewriter.
In modern Linux, a TTY is a terminal device. A PTY (pseudo-terminal) provides a software-based terminal interface.

STDIN: STDIN stands for Standard Input.
In Linux, every process normally has three standard streams:

| Stream | Full name | File descriptor | Purpose |
|------|------|------| --- |
| STDIN | Standard Input | 0 | Receive Input|
| STDOUT | Standard Output | 1 | Display normal output|
| STDERR | Standard Error | 2 | Display error messages |

Example: 
``` bash
cat
```
'cat' reads data from STDIN and prints it to STDOUT.

### JSON(JavaScript Object Notation)
JSON provides a standardized way for different programs to communicate with each other.

Example:
```JSON
{
  "name": "Tom",
  "age": 25,
  "is_student": true,
  "skills": ["Python", "Docker", "Linux"]
}
```
##### supported data types:
| Type | Example | Description |
|---|---|---|
| String | "hello" | Text, using double quotes |
| Number | 123 | Integer or decimal |
| Boolean | true | True or false |
| Null | null | No value |
| Object | {"age": 25} | Key-value pairs |
| Array | [1, 2, 3] | Ordered collection |
