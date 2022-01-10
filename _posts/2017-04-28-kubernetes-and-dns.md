---
layout: post
title:  "Kubernetes and dns"
date:   2017-04-28 10:44:14 +0100
categories: cloud
tags: orientme kubernetes connections-6
author: Tom Bosmans
---
Kubernetes apparently doesn't use a host file, but instead relies on DNS.  So when setting up Orient Me (for Connections 6) on a test environment, you may run into problems. https://github.com/kubernetes/dns/issues/55 

Then you may want to look back to this older blog entry : 
[Setup dnsmasq for proof of concept]({{ site.baseurl }}{% link _posts/2014-09-01-setup-dnsmasq-for-test-environments.md %})

You're welcome :-) 

To keep with the docker mechanism, look at this to make your life easier <https://github.com/jpillora/docker-dnsmasq> 

Note that this is obviously not the only solution,  you can also follow these instructions <http://www.robertoboccadoro.com/2017/04/13/orientme-in-a-test-environment-how-to-make-it-work>
