# Docker Networking

[TOC]

### Default Networks
When we install Docker, it auto creates three networks:
- bridge
The default network a container attaches to. 
we can specify network choice by:
```
docker run ubuntu --network=host
```
Container inside the bridge get an internal IP address, usually in 172.17.x.x. Port mapping required.

- none
Containers inside none are not attached to any network.
- host
This takes out any network isolation between the Docker host and the docker container. Port mapping not required.

### User-defined Networks
We can customize networks by setting subnet:
```
docker network create \
--driver bridge \
--subnet 182.18.0.0/16 \
custom-isolated-network
```
To check network settings and the IP address assigned to an existing container:
```
docker inspect xxx
```
### Embedded DNS(<u>Only available in user-defined networks</u>)
Containers can access each other through domain names.
In a user-defined network, Docker has an embedded DNS server, allowing containers to access each other with domain names(aka container names in docker). <u>The built-in DNS server always runs at address 127.0.0.11</u>
```
docker network create --driver bridge my-app
docker run -d --name=mysql --network=my-app mysql
docker run -d --name=web --network=my-app my-webapp
```
Note: Since Docker compose always create a user-defined network for the project, service name DNS is always works in Docker compose.

### Under the Hood
##### Network Namespaces:
Separate namespaces for each container
##### Virtual Ethernet Part:
Connect containers together

# Explanation and Notification
### Things regarding network
##### network portion and host portion
Example: 172.12.0.0/24 is an IPv4 CIDR(Classless Inter-Domain Routing)notation
- 172.12.0.0: The network address
- /24: indicates that the first 24 bits are reserved for the Network portion of the IP address. The rest 8 bits are for Host
- Subnet mask: /24 corresponds to:
```
255.255.255.0
```
- Available IP addresses
|Property|Value|
|---|---|
|Network address|172.12.0.0|
|Subnet mask|255.255.255.0|
|First usable IP|172.12.0.1|
|Last usable IP|172.12.0.254|
|Broadcast address|172.12.0.255|
|Usable host addresses|254|
|Total addresses|256|

### Gateway
A gateway is a network device allowing a computer to communicate with devices outside its own local network. In most situations, the gateway is the router, usually assigned with IP xxx.xxx.xxx.1