# Docker Compose

[TOC]


Docker Compose: To run multiple containers at the same time, dealing with .yaml files.

Example:

```yaml
# compose.yaml
services:
  web:
    image:"Bobwise2001/simple-webapp"
  database:
    image: "mongodb"
  messaging:
    image: "redis:alpine"
  orchestration:
    image: "ansible"
```
```
# To run those multiple containers
docker compose up
```
**Note: changes in yaml configuration all apply to running containers on a single Docker host.**

### Link(old docker method)
Consider this application stack: 
vote(python)->redis(Redis)->worker(.NET)->db(PostgreSQL)->result(Node.js)
```
docker run -d --name=redis redis
docker run -d --name=db postgres:14
docker run -d --name=vote -p 5000:80 voting-app
docker run -d --name=result -p 5001:80 result-app
docker run -d --name=worker worker
```
However, those sequentially run containers are not connected.
To link those containers:
```
docker run -d --name=vote --link=redis -p 5000:80 voting-app
docker run -d --name=result --link=db -p 5001:80 result-app
docker run -d --name=worker --link=redis --link=db work
```

### User-Defined Networks(current docker method)
Make a network, and add containers to it while running them:
```
docker network create vote-net

docker run -d --name=redis --network=vote-net redis
docker run -d --name=db --network=vote-net postgres:14
docker run -d --name=vote --network=vote-net -p 5000:80 voting-app
docker run -d --name=result --network=vote-net -p 5001:80 result-app
docker run -d --name=worker --network=vote-net worker
```
Then, write the Compose file:
**Note: specify the container names, image names and options used(in this case, it's port mapping)**
```yaml
# compose.yaml
services:
  redis:
    image:redis
  db:
    image: postgres:14
  vote:
    image: voting-app
    ports:
      - 5000:80
  result:
    image: result-app
    ports:
      - 5001:80
  worker:
    image: worker
```
Lastly, one more commmand to bring up the entire application stack:
```
docker compose up
```

### Build Custom Images
We can build images in the process of docker compose by specifying the location(containing the source codes and Dockerfile), in which to build an image, in the YAML compose file
```
# compose.yaml
services:
  redis:
    image:redis
  db:
    image: postgres:14
  vote:
    build: ./vote
    ports:
      - 5000:80
  result:
    build: ./result
    ports:
      - 5001:80
  worker:
    build: ./worker
```

### Four Compose File Versions
##### version:1 (LEGACY)
Everything is defined at the root. Links are necessary.
```
redis:
  image: redis
db:
  image: postgres:9.4
vote:
  image: voting-app
  ports:
    -5000:80
  links:
    - redis
```
##### version:2 (LEGACY)
Everything is encapsulated in a services section. Docker can access by refering to service name. Dependency replaces links.
```
vesion: 2
services:
  redis:
    image: redis
  db:
    image: postgres:9.4
  vote:
    image: voting-app
    ports:
      - 5000:80
    depends_on:
      - redis
```
##### version:3 (LEGACY)
```
version: 3
services:
  redis:
    image: redis
  db:
    image: postgres:9.4
  vote:
    image: voting-app
    ports:
      - 5000:80
    deploy:
      replicas: 2
```
##### version:4 (currently used)
```
services:
  redis:
    image: redis
  db:
    image: postgres:9.4
  vote:
    image: voting-app
    ports:
      - 5000:80
    depends_on:
      -redis
```

### Custom Networks for Isolation
```yaml
services:
  redis:
    image: redis
    networks: [back-end]
  db:
    image: postgres:14
    networks: [back-end]
  vote:
    image: voting-app
    ports: ["5000:80"]
    networks: [front-end, back-end]
  result:
    image: result-app
    prots: ["5001:80"]
    networks: [front-end, back-end]
  worker:
    image: worker
    networks: [back-end]
networks:
  front-end:
  back-end:
```
network: front-end
- vote
- result

network: back-end
- vote
- redis
- worker
- db
- result

**Idea: To separate user-generated traffic(front-end) from application's internal traffic(back-end), we create a 'front-end' network for users and a 'back-end' network for internal communication.**



# Explanation & Notification
### redis
We can view redis as an in-memory database

### Data flow of a voting application stack
vote(python)->redis(Redis)->worker(.NET)->db(PostgreSQL)->result(Node.js)
**Idea: Though different application requires diverse environments, we can set up the entire application stack made of diverse components on Docker**

### Why specify a container's name?
Answer: to refer to the name when we create a link.

