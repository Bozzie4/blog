---
layout: post
title:  "WebSEAL with Mockoon"
date: 2022-12-14 09:00:00 +0100
categories: isva
tags: isam isva webseal mockoon ibm testing
author: Tom Bosmans
---

In a development/test scenario the backends you are supposed to connect to in production, are sometimes not (yet) available.

[Mockoon](https://mockoon.com/ "Mockoon") is an opensource tool that allows you to run fake APIs, to mimic whatever you're going to actually build.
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

You can download the version you need here : [Mockoon downloads](https://mockoon.com/download/ "Mockoon downloads")

## cli

The cli also comes in 2 flavors : an installable and a container.
I'm using the container here:

Get the container (for example, using podman as normal user)

    podman pull docker.io/mockoon/cli

```bash
Trying to pull docker.io/mockoon/cli:latest...
Getting image source signatures
Copying blob 178539a44936 done  
Copying blob 8921db27df28 done  
Copying blob ab15903128fe done  
Copying blob 46ee9f8a4f5c done  
Copying blob 859ef990dca3 done  
Copying blob 145f36c4025f done  
Copying config 90760809e1 done  
Writing manifest to image destination
Storing signatures
````

# Develop the service

When you first start the UI application, there's a Demo application already in there.

You can also import this [mockoon-service.json](/assets/files/mockoon/mockoon-service.json "mockoon-service.json") (via `File/Open Environment` ).

It will look like this:

![Image:mockoon ui](/assets/img/mockoon/mockoon-service.png)

The service is really simple: when you call it, it will respond with a JSON that contains the first part of the uri that you requested, and with the IV-USER header.

This is also the reason a simple webserver is not helpful in this case: you'd need to define all or at least a lot more paths upfront.
This mockoon service will always respond with a valid "page".

# Gentlemen, start your containers

On a linux server/client, we can run the services that we've developed locally.

````bash
mockoon$ podman run --replace --name mockoon-service -d -v ./mockoon-service.json:/data -p 3001:3001 mockoon/cli:latest -d data -p 3001
6bcb00f1b48fd04c82da9c95993645afeba563031ac117c88b1c88f8ede2ffe8
````

You'll need to see a running container using (`podman ps`)

```bash
CONTAINER ID  IMAGE                         COMMAND          CREATED        STATUS            PORTS                   NAMES
4c7b03e0ff9e  docker.io/mockoon/cli:latest  -d data -p 3001  9 seconds ago  Up 9 seconds ago  0.0.0.0:3001->3001/tcp  mockoon-service
```

If you don't see a running container, you need to prepare an selinux policy (or disable selinux in the container altogether),
see below under [SELinux policy for rootless podman on RHEL](#udica).

You can then test the service:

```bash
$ curl http://localhost:3001/mockoon/root/root
{
  "uri": "root",
  "user": "anonymous"
}
```

# Create a tcp junction

You can now create a TCP WebSeal junction to point to your mockoon mock service.



# Configure a jwt junction



# <a name="udica"></a>SELinux policy for rootless podman on RHEL

If you try to run rootless podman on a RHEL server, it's probably not going to work.
You will need to prepare a proper selinux policy , or simply start without selinux enabled.

## Udica

Udica can be used to create selinux policies
<https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/using_selinux/creating-selinux-policies-for-containers_using-selinux#introduction-to-udica_creating-selinux-policies-for-containers>

Install udica

     sudo yum install -y udica

Start the container without selinux:

    podman run -d --replace --name mockoon-service -v ./mockoon-service.json:/data:ro --security-opt="label:disable" -p 3001:3001 mockoon/cli:latest -d data -p 3001

Get the container name, check it's running

    podman ps

Generate the container configuration:

    podman inspect mockoon-service > mockoon-container.json

Run udica:

    sudo udica -j mockoon-container.json mockoon-service

That command creates this output:

```bash
Policy mockoon-service created!

Please load these modules using:
# semodule -i mockoon-service.cil /usr/share/udica/templates/{base_container.cil,net_container.cil}

Restart the container with: "--security-opt label=type:mockoon-service.process" parameter
```

Perform what udica suggest:

    sudo semodule -i mockoon-service.cil /usr/share/udica/templates/{base_container.cil,net_container.cil}

Now run with `--security-opt label=type:mockoon-service.process`

    podman run -d --replace --name mockoon-service -v ./mockoon-service.json:/data:ro --security-opt label=type:mockoon-service.process -p 3001:3001 mockoon/cli:latest -d data -p 3001


The `mockoon-service.cil` file can be deployed on other systems , for root-less podman:
I suppose you may need to install udica on those systems as well.

mockoon-service.cli:

```bash
(block mockoon-service
   (blockinherit container)
   (blockinherit restricted_net_container)
   (allow process ntop_port_t ( tcp_socket (  name_bind )))
   (allow process user_home_t ( dir ( getattr ioctl lock open read search )))
   (allow process user_home_t ( file ( getattr ioctl lock open read )))
   (allow process user_home_t ( fifo_file ( getattr open read lock ioctl )))
   (allow process user_home_t ( sock_file ( getattr open read )))
)
```