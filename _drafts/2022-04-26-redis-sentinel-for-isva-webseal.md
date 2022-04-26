---
layout: post
title:  "Redis Sentinel for ISVA WebSEAL"
date:   2022-04-26 10:40:42 +0100
categories: isva
tags: isam redis sentinel iag
author: Tom Bosmans
---
Redis is a key-value in-memory database. [Redis.io](https://redis.io).
You can use Redis since version 10.0.1 in ISVA/ISAM as an alternative to the DSC (Distributed Session Cache) in WebSEAL and also in the Federation component as a replacement for the HVDB in some situations. Although it's not possible yet to store everything in Redis , I think this will be so in the future.

The advantages of using Redis instead of the traditional DSC is that it no longer requires having to use a cluster and that it scales much better.

Redis clusters are not supported in ISAM, but Redis Sentinels are.  So to achieve hign availibility, you must turn to a setup using at least 1 Redis replica with the supporting Redis Sentinels.  Redis sentinel brings resilience to the solution, but it's not a scaling solution.

Redis Sentinels work together with a master-replica setup.

Redis Sentinel is a separate service that runs alongside the Redis datastore and that monitors the health of the master.
They can promote a replica to master, when they agree that the current master no longer responds.  To do that, they use quorum mechanism.  Because of this mechanism, you MUST have (at least) 3 sentinel servers, so you can set the required quorum to 2 (at least).

An important side note here is that the Redis client that is used should support Sentinels as well.  The logic to switch to a new master, should be provided by the client.

## Redis



## Sentinel

## Configuration in ISAM

The documentation is a bit sparse at the moment, although the actual implementation is pretty simple.


## Logging & Tracing



<!-- [Link]({{ site.baseurl }}{% link _posts/2012-11-30-3.-install-tivoli-directory-server.md %} "Install Tivoli Directory server"). -->