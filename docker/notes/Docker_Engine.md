# Docker Engine

[TOC]


**Concept:** Docker Engine is simply a host with Docker installed on it. When we install Docker on a Linux host, we're actually installing three different components: 
1. Docker Daemon
2. REST API Sever
3. Docker CLI
##### Docker Daemon:
The Docker daemon is a background process managing Docker objects, such as images, containers, volumes and networks.
##### REST API(exposed by the Daemon)
The Docker REST API server is the API interface that programs can use to talk to the daemon and send instructions. On top of REST API, we can even build our own tools.

##### Docker CLI
The Docker CLI is the command-line interface used to run containers, stop them, destroy images, etc. **CLK talks to Daemon through API.**

### Remote Docker Engine
Note: the Docker CLI needn't be on the same host as the Daemon. It could be on another system.(e.g. CLI on my laptop, Docker engine on a remote host)

Example: 
```
docker -H=192.168.1.100:2376 --tlsverify ps
```
The above runs 'docker ps' on a remote docker engine, at 192.16t8.1.100 Port 8810, using TLS verify flag.

Note: The old port 2375 uses plain TCP without protection. Current port 2376 uss TLS protection. Alternatively, we can use SSH Tunnel(recommended).
```
ssh://user@host
```

### Underneath the daemon
- docker CLI
interface for users

- dockerd Daemon
manages images, networks, volumes, Docker Hub auth, REST API

- containerd Runtime(not Docker-specific, knows nothing about Docker)
pulls images, manages container lifecycle, supervises containers

- runc OCI(Open Container Initiative)
low-level launcher. Givern an image and a config, it calls the kernel to set up namespaces, cgroups and execute process

**Note: Kubernetes didn't use dockerd, it was talking directly to containerd underneath**

# Docker Storage
### Where Docker Stores Files
/var/lib/docker/
- containers/
runtime state for each container
- image/
image metadata + layer index
- volumes/
named-volume storage
- overlay2/
the layered filesystem
### Layered Architecture
Layer Reuse: for the identical layers the former builds have built, new builds will not build again, using the existing cache. In this way, it saves space cost.

### Copy-on-Write
Things in the image keep unchanged throught out running of a container. Changes to files are kept in a Container Layer. For example, We copy the source code app.py at /opt/source-code while building the image. If we modiefy it while running a container based on this image, the modified app.py is <u>copied</u> to Container Layer READ-WRITE. When the container gets removed, all the changes in READ-WRITE are gone.

### Persistent Volumes: for keeping the data containers wrote
Consider we're running a database container and want to preserve what the container wrote, we shall attach a persistent volume.
```
docker volume create datavolume
```
This create a folder called datavolume under /var/lib/docker/volumes/ <u>in the docker host</u> (for Windows, it's  in the DockerDesktop's Linux VM)

```
docker run -v datavolume:/var/lib/mysql mysql
```
This maps datavolume to /var/lib/mysql in a mysql container. In another word, this creates a new container and mounts data volume into <u>mysql directory inside the container</u>. 
In this way, all data written by the database is infact stored on the volume on the Docker host. Even if the container is removed, the data is still there.
### In the case we already have a path storing data
```
# existing data on host at /data/mysql/
docker run -v /data/mysql:/var/lib/mysql mysql
```
This specifies a path to map to the mysql directory in the container

### Modern --mount Syntax
```
docker run --mount type=bind,source=/data/mysql,target=/var/lib/mysql mysql
```

### Storage Drivers
A storage driver is responsible for managing file system, creating writable layer and implement copy-on-write.

# Explanation and Notification
### About transmission safety
##### TLS:
Transport Layer Security. It grants 3 functionalities: Encryption, Authentification and Integrity.

##### SSH:
Secure Shell, a protocal for securely accessing and managing remote hosts through Internet.

### Some Linux things 
##### Namespaces:
A namespace is a feature provided by Linux kernel to isolate system resources for processes, allowing processes to have different views of the same OS. For example, two Docker containers can run on the same Linux host but see different process IDs, network interfaces and filesystems.

**Note: The PID inside a container does not necessarily match the actual PID on the host.**

**Common Linux Namespaces:**
|Namespace|Resource isolated|Purpose|
|---|---|---|
|PID|Process IDs|Isolates process ID numbers|
|NET|Network|Isolates network interfaces, IP addresses, ports etc.|
|MNT|Mount|Isolates filesystem mount points|
|UTS(Unix Timesharing Systems)|Hostname|Isolates hostname and domain name|
|IPC|Inter-process Communication|Isolates inter-process communication resources|
|USER|User IDs|Isolates user and group IDs|
|CGROUP|cgroup view|Isolates the cgroup view of a process|
|TIME|System clock|Isolates certain system clocks|

Example:
Container view:
```
$ ps
PID    COMMAND
1      nginx
9      nginx-worker
10     nginx-worker
```
Host view:
```
$ ps
PID    COMMAND
1      /sbin/init
892    sshd
1402   systemd-journal
8472   nginx
8479   nginx-worker
8480   nginx-worker
```

##### Cgroup(Control Group)
Cgroup is another Linux kernel feature managing and limiting resource cunsumption by <u>groups of processes</u>.
```
docker run --cpus=0.5 ubuntu
docker run --memory=100m ubuntu
# memory unit: Byte
```
### cat
```bash
cat test.txt
```
Given a filename argument, 'cat'  opens the specified file, reads its contents and writes the contents to the destination of stdout.
```bash
cat
```
Without any argument, 'cat' reads in stdin and moves the content to the destination of stdout.

### A Bash Script
```bash
#!/bin/bash
# Shows the customer data stored in the mysql-db container.
# Waits up to 2 minutes while the container's database is still starting or being written.
for i in $(seq 1 60); do
  docker inspect mysql-db >/dev/null 2>&1 || break
  n=$(docker exec mysql-db mysql -N -s -pdb_pass123 -e 'SELECT COUNT(*) FROM foo.myTable' 2>/dev/null)
  [ -n "$n" ] && [ "$n" != "0" ] && break
  [ "$i" = 1 ] && echo "Waiting for the database..."
  sleep 2
done
docker exec mysql-db mysql -pdb_pass123 -e 'use foo; select * from myTable'
```
##### shebang
```bash
#!/bin/bash
```
Tells Linux to execute the script using the Bash interpreter
##### The for loop
```bash
for i in $(seq 1 60); do
...
done
```
'seq 1 60' generates numbers from 1 to 60
##### Check whether the container exists
```bash
docker inspect mysql-db >/dev/null 2>&1 || break
```
explanation:
```
docker inspect mysql-db
```
If the container exists, Docker returns JSON information, including its ID, configurations, network settings, mounts and state.

If the container doesn't exist, Docker returns an error. 

```
>/dev/null
```
This is output redirection, redirecting the stdout of the command immediately before it to /dev/null.
/dev/null is a special Linux device that discards anything written to it.
(we can think of it as a black hole for command output)

```
2>&1
```
In Linux, processes usually have three standard file descriptors:
|File descriptor|Name|Purpose|Default Destination|
|---|---|---|---|
|0|stdin|Standard input|Keyboard|
|1|stdout|Standard output|Terminal|
|2|stderr|Standard error|Terminal|

'2' refers to stderr
'&1' refers to the destination of stdout
Hence, '2>&1' sets the destination of stderr to the destination of stdout

```bash
|| break
```
'||': if the left side command fails, then perform the right side command.

##### Execute SQL quiry and save values
```bash
n=$(docker exec mysql-db mysql -N -s -pdb_pass123 -e 'SELECT COUNT(*) FROM foo.myTable' 2>/dev/null)
```
```bash
mysql -N -s -pdb_pass123 -e 'SELECT COUNT(*) FROM foo.myTable'
```
sets parameters for mysql.
-N: not displaying Column Names
-s: Silent mode(decreased formated output)
-pdb_pass123: set mysql password as db_pass123
```
-e 'SELECT COUNT(*) FROM foo.myTable'
```
-e: abbreviation for --execute
COUNT(*): the number of records in the table
foo: name of the database
myTable: name of the data table
SELECT xxx FROM [name of talbe]: SQL quiry statement, returns xxx by inquirying table.
##### Check empty string and zero string
```
[ -n "$n" ] && [ "$n" != "0" ] && break
```
$: Variable Expansion, retrieving the value of a variable.
```
n="25"
echo n
# n
echo $n
# 25

n=""
echo $n
# (no output)
echo "$n"
# ""
```
-n: 'non-empty', judges whether the target is an empty string

&&: executes the right side only if the left side succeeds

##### mysql command
```
mysql -pdb_pass123 -e 'use foo; select * from myTable'
```
use foo: switch to the database named 'foo'
select * from myTable: inquiry all the columns from the table named myTable.











