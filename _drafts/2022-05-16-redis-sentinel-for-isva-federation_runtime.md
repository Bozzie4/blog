---
layout: post
title:  "Redis Sentinel for ISVA Federation runtime"
date:   2022-05-16 11:40:42 +0100
categories: isva
tags: isam redis sentinel iag ibm isva federation
author: Tom Bosmans
---

This is a follow up post for this one: 
[Link]({{ site.baseurl }}{% link _posts/2022-04-26-redis-sentinel-for-isva-webseal.md %} "Redis for WebSEAL")

The previous post describes how to setup Redis for use with WebSEAL, this one describes how to do it for the Federation / AAC Runtime.


# Redis

## infrastructure

You can use the same infrastructure for the Redis Sentinel setup that you used for WebSeal.  However, there may be good reasons to create a separate setup, especially if your WebSEAL machines are in a different network (typically DMZ) than your Federation machines.

So to recap : you need (at least) 3 systems

- 1 master (+sentinel)
- 1 slave (+sentinel)
- 1 additional sentinel

## Installation

In all cases, the `redis` package includes both the redis database and sentinel.

### Red Hat Enterprise Linux 8

In RHEL 8, Redis 6 is supplied as a Yum module.  Don't install using 'simple' yum commands, because you'll end up with Redis 5.

    sudo yum module install "@redis:6/common"

### Fedora

In Fedora, you can simply install Redis using yum or dnf.

    sudo yum install redis

## Base configuration

All redis servers should have the same configuration, except for the "replicaof" setting.
These keys should be modified for a working setup: 

````
bind <external ip address of your server> 127.0.0.1
port 6379
daemonize yes
protected-mode yes
supervised auto
replica-read-only yes
````

Specifically, the users that you've defined for replication, for sentinel and for your clients should be in ALL redis.conf files (both master and replica).

> *WARNING*
> There's an important change here : the default user needs to be active and requires the `hello` rights for the Sentinel configuration in Federation to work.
> Here's a link to a Stack Overflow question that is related to this problem: https://stackoverflow.com/questions/66901597/rediscommandexecutionexception-in-java-lettuce-redis-client

````
user default on nopass -@all +hello
user isam on +@all -CONFIG allkeys >ThePassWordForISAM
user sentinel-user on +client +subscribe +publish +ping +info +multi +slaveof +replicaof +config +client +exec >SENTINELRANDOMPASSWORD
user replica-user on +@all allkeys >REPLICARANDOMPASSWORD
````


And the masteruser/masterauth that are used for replication, should also be in ALL redis.conf files.

````
masteruser replica-user
masterauth REPLICARANDOMPASSWORD
````

This needs to be in the master's redis.conf file as well, because when the failover happens the master becomes a replica and won't be able to replicate if it doesn't have the credentials.

## Configuration for replica

The replica should be configured to connect to the host and port of the master.

````
replicaof <ip address of the master> 6397
````

This configuration parameter should not exist on the master, because that will break things.

## Firewall

You should have firewall rules in place so only systems that are allowed to connect to Redis, can connect to Redis.

Redis should definitely not be exposed to the internet!

There's a difference here between how WebSEAL connects versus how the Lettuce client in the Federation runtime connects:  the Lettuce client does use Sentinel, so your Federation runtimes need to be able to access both the Redis port (6379) and the Sentinel port (26379).

## Sentinel

The only configuration that is necessary on the sentinels, is connecting it to the master.
Since we use protected mode, we also need to supply the authentication data for our `sentinel-user`.

````
#MUST use bind <external_ip> 127.0.0.1
bind <external ip address of your server> 127.0.0.1
port 26379
sentinel monitor mymaster <master ip address> 6379 2

sentinel auth-user mymaster sentinel-user
sentinel auth-pass mymaster SENTINELRANDOMPASSWORD
# Default is 30 seconds.
sentinel down-after-milliseconds mymaster 5000
# Default is 3 minutes - 180000
sentinel failover-timeout mymaster 9000
````

> **NOTE** : the order of interfaces for `bind` is very important: the loopback interface should not be the first one!

You should check the sentinel log, to verify the sentinel can connect to the master, detects the other replica(s) and that it can detect failures.


## Start Redis and Sentinels

To start everything, you can use the services that are created:

    sudo systemctl start redis
    sudo systemctl start redis-sentinel

You can also enable them to start on boot, if you like.

    sudo systemctl enable redis
    sudo systemctl enable redis-sentinel

# ISAM/ISVA 10.0.3(+)

## Redis for the Federation runtime



## Configuration in ISAM

The documentation is again a bit sparse at the moment, although the actual implementation is pretty simple.


### Create Redis Server Connection

There's a new Redis Server Connection type (starting in 10.0.2), where you can configure the connection to your Redis (Sentinel) environment.

![Image:Redis server connection](/assets/img/redis_serverconnection_redis.PNG "redis server connection")

Servers:

![Image:Redis server connection servers](/assets/img/redis_server_connection_redis_servers.PNG)

### Configure Advanced configuration properties

In 10.0.3, there's been a change to the options for the storage of persistent, shared data for the Federation runtime.  
Previously, you could select:

- DSC
- HVDB

Starting in 10.0.3, this changed to a 2 step configuration:

- DSC
- DMap

For the DMap option, you then have 2 choices for the actual store:

- Redis
- HVDB

The option to not use shared, persistent storage also still exists (as it did pre-10.0.3) - in memory.

![Image:Federation store for Redis](/assets/img/redis_federation_session_persistence_store.PNG)

## Test

If you now login to the reverse proxy, your session will be stored in Redis.

You can use a multitude Redis client to look at the session in the datastore, but the installation of redis comes with the `redis-cli`.

### Redis cli

````
redis-cli -h <master_ip> -p 6379
````

This connects to the redis server, so you can authenticate and run commands.
````
AUTH isam ThePassWordForISAM
KEYS *
````

You can now see the isam keys.

### Test fail over

To force a failover, you can use the DEBUG command.  This will make the replica take over the role of the master, and demote the master to replica.

````
AUTH isam ThePassWordForISAM
DEBUG sleep 30
````

During this action, you should remain logged in to ISAM.

After the failure occurred, the master should now be a replica. You can check that using the `info` command.
If you still have the redis-cli open, you'll have to login again.

````
AUTH isam ThePassWordForISAM
info replication
````

# Logging & Tracing
<a name="logging"></a>

## Logging



## Tracing


### Trace file example






<!-- [Link]({{ site.baseurl }}{% link _posts/2012-11-30-3.-install-tivoli-directory-server.md %} "Install Tivoli Directory server"). -->