---
layout: post
title:  "WebSEAL with Mockoon"
date: 2022-12-14 09:00:00 +0100
categories: isva
tags: isam isva webseal mockoon ibm testing
author: Tom Bosmans
---

In a development/test scenario the backends you are supposed to connect to in production, are sometimes not (yet) available.

Mockoon ([Link](https://mockoon.com/ "Mockoon")) is an opensource tool that allows you to run fake APIs, to mimic whatever you're going to actually build.
Using a tool like this allows you to already work with the API while it's still under development.  

In a recent engagement, I needed to quickly be able to verify a WebSEAL setup that uses the (relatively) new POP option to use credential attributes for authentication.
To test the rules, you could obviously simply apply them to local files on WebSEAL, or use one of the `local-apps`, or use one of the applications on the AAC (for instance, mobile demo).
Or you could quickly start up a simple webserver (like Apache or Nginx).

But all these options require you to define something in the backend (the actual URI path) and something on WebSEAL (the Object in the policy database).

Mockoon allows you to very simply just always respond to anything you configure in WebSEAL , without actually needing to change anything on the backend.


# Mockoon

So Mockoon has 2 parts:
- a UI interface to create the mock api parts
- a cli to run the mock apis

## ui interface

You can download the version you need here : [Link](https://mockoon.com/download/ "Mockoon downloads")

## cli

The cli also comes in 2 flavors : an installable and a container.
I'm using the container here:

Get the container (for example, using podman as normal user)

    podman pull docker.io/mockoon/cli

# Develop the service



# Linux server

On a linux server/client, we can run the services that we've developed locally.

    podman run --replace --name mockoon-service -d -v ./mockoon-service.json:/data -p 3001:3001 mockoon/cli:latest -d data -p 3001

This doesn't work, so we need to prepare an selinux policy