# Docker Registry

### Concept
Docker registry is the central repository of all Docker images.

### Anatomy of an Image Name
```
docker run nignx
```
docker.io/library/nginx
nginx: repository name
library: this space is for username. If no username specified, library is set by default.
docker.io: DNS name for docker hub

### Other public Registries
- ghcr.io: github container registry
- <account>.dkr.ecr.<region>.amazonaws.com: AWS's elastic container registry
- <name>.azurecr.io: Azurecr's own container registry
- *-docker.pkg.dev: Google's artifact registry

### Docker Hub Pull Rate Limits
- unauthenticated: 100pulls/6hrs/IP
- Free tier: 200pulls/6hrs
- Paid tier: unlimited

### Private Registries
Note: always login before pulling from or pushing to a private registry

### Run Your Own Registry
Docker registry itself is an application and has its own image, running at port 5000 by default.
To run a custom registry:
```
docker run -d -p 5000:5000 --name registry registry:2
docker image tag my-image localhost:5000/my-image
docker push localhost:5000/my-image
docker pull localhost:5000/my-image

# for registry on a remote host
docker pull 192.168.56.100:5000/my-image
```
docker image tag: tag the image with the private registry URL in it. 



# Explanation & Notification
### on premise:
premise: 前提/假设
on premise: 本地部署
