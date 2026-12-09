# Docker Image

[TOC]

# Create a Docker image
**1)Create a Dockerfile**
Example:
```
FROM ubuntu

RUN apt-get update

RUN apt-get install -y python3-flask

COPY app.py /opt/app.py

ENV FLASK_APP=/opt/app.py

ENTRYPOINT flask run --host=0.0.0.0

//instructions: FROM, RUN, COPY, ENV, ENTRYPOINT
//arguments: everything on the right
```
FROM instruction defines what the base OS should be for this container. Every image is based on another image, either an OS or another image based on an OS image.Every Dockerfile must start with a FROM instruction


RUN instruction tells Docker to run a particular command on the based image

COPY instruction copies files from the local system onto the Docker image

ENV instruction sets an environment variable inside the image

ENTRYPOINT instruction specifies the command to run when the image is run as a container

**2)Then build the image**
```
docker build -t Bobwise2001/my-custom-app
```
Bobwise2001: account name
my-custom-app: image name

**3)Upload the image**
```
docker push Bobwise2001/my-custom-app
```

### Layered Architecture(thoughts of caching)
In a Docker image, things are arranged in layers(In this way, only the layers above the updated layer need rebuild. The rest part of layers are cached, free of rebuild)
1st layer: FROM...
2nd layer: RUN...
...

To show an image's architecture:
```
docker history image_name
```

# Problems with Traditional Docker Builds
### Problem#1-packages re-download every build
When we change the source code and rebuild, all packages will be downloaded all over again from skretch, wasting time.

### Problem#2-secrets leak into image metadata
People often use build argument to use credentials(API keys, token, password), rather than explicitly store them in the image.
```
docker build --build-arg API_KEY=mysecretkey -t myapp .
```
However, in this way, API key would be leaked into image metadata
```
docker history --no-trunc myapp
```
The above command reveals all the commands used for image build

### Problem#3-architecture lock-in
AMD64(advanced micro device 64bit,aka x86) versus ARM64(advanced RISC machine 64bit)
If the production server happens to be the opposite architecture, the image won't run successfully. We need to set up seperate build machine or string them together with QEMU emulation by hand.

### Problem#4-independent stages run sequentially
Suppose we FROM node AS for frontend and FROM golang AS for beckend, these 2 instructions are independent and should be built in parallel. However, traditional docker build them in sequence.

### Crux of all the problems above: too old legacy engine

# Modern Builds with Buildkit

### Fix#1-cache mounts
```
# syntax=docker/dockerfile:1

FROM python:3

RUN --mount=type=cache,target=/root/.cache/pip \
pip install flask flask-mysql

COPY app.py/app/
ENTRYPOINT ["python", "/app/app.py"]
```
Note: **'# syntax=docker/dockerfile:1'** is not a comment. It's a directive, telling Buildkit to use the modern Dockerfile frontend, which unlocks mount syntax. It's necessary if we use modern build features. (Bobwise2001: Current Docker Build already applies modern build features. This line of directive is not needed)
### Fix#2-secret mounts
```
# syntax=docker/dockerfile:1

FROM alpine
RUN apk add --no-cache curl

RUN --mount=type=secret,id=mykey\
curl -H "Authorization: Bearer $(cat /run/secrets/mykey)"\
https://api.example.com/private
```
```
docker buildx build --secret id=mykey,src=./key.txt -t myapp .
```
Buildkit reads our secret file from our local file system, mounts it into the build container at /run/secrets/mykey for the duration of that one run step, and then unmounts it the moment the step finishes. In this way, secrets never present in any layer or history.

### Fix#3-multi-platform builds
```
docker buildx build --platform linux/amd64, linux/arm64 -t Bobwise2001/my-simple-webapp --push .
```
Buildkit builds the images for 2 architectures and gives them a single name as a multi-arch manifest. When someone pulls the image, Docker automatically pulls the image version with suitable architecture.

### Fix#4-parallel stages
```
FROM node:20 AS frontend
COPY frontend/ /src/
RUN cd /src && npm ci && npm run build

FROM golang:1.22 AS backend
COPY backend/ /src/
RUN cd /src && go build -o /out/server ./...

FROM alpine
COPY --from-frontend /src/dist /app/static/
COPY --from-backend /out/server/app/
ENTRYPOINT ["/app/server"]
```
Buildkit runs the independent pieces side by side. It figures out parallelism on its own.

# Docker Init
docker init is a template scaffolder, not an AI tool. It provides a sensible configuration for a typical app in our language, not a finished solution for our specific app. Most projects need hand edits afterward.
**Idea: docker init helps with a starting line. It's not a finishing line.**
```
cd target-app-directory
docker init
```
docker init walks us through a short interactive prompt. Answering them yields 4 files:
1)Dockerfiel
2).dockerignore
sensible entries for our language
3)compose.yaml
a starter compose file, defining a single service with our port mapped
4)README.Docker.md
a short guild on how to build and run the thing

# Command&Entrypoint
CMD pass arguments to Entrypoint instruction, when both are written in JSON list format
```
COPY docker-entrypoint.sh /user/local/bin/
ENTRYPOINT ["docker-entrypoint.sh"]
CMD["apache2-foreground"]
```
The final command run at startup when the image is run is: 
```
docker-entrypoint.sh apache2-foreground
```

# Read from the Environment
```python
#app.py
import os
from flask import Flask, render_template

app = Flask(__name__)
# color = "red" 
# since the image need to be rebuilt if we modify the source code, we had better set the color through environment variable
color = os.environ.get('APP_COLOR')
@app.route("/")
def main():
  print(color)
  return render_template('hello.html', color=color)

if __name__ == "__main__":
  app.run(host="0.0.0.0", port = "8080")
```
```
export APP_COLOR=blue; python app.py
```
Use docker inspect to check the existing environment variables on a running container:
```
docker inspect xxx
```
# Explanation & Notification
### Some Linux/Bash things
-y: to auto answer 'yes' cross the process of installation
```
apt-get install -y python3-flask
```

echo: prints the value of a variable or string onto STDOUT(usually the the terminal)
```
root: /# echo $HOME
/root
```

export: sets environment variables
```
export AGE = 25
```
### Python Decorator Syntax
Decorator is used to add function to some function, without changing the function itself. The decoration syntax '@' adds a shortcut for using a decorator.
```python
def decorator(func):
  def wrapper():
    print("before execution")
    func()
    print("after execution")
  return wrapper

def say_hello():
  print("Hello")

say_hello = decorator(say_hello)

say_hello()
```
Is equivalent to 
```python
def decorator(func):
  def wrapper():
    print("before execution")
    func()
    print("after execution")
  return wrapper

@decorator
def say_hello():
  print("Hello")

say_hello()
```
### QEMU Emulation
QEMU Emulation allows us to emulate diffirent architectures on computers.

### Scaffolding 脚手架
Generate initial structures, directories and basic codes for a project
