---
layout: post
title:  "TITLE"
date:   2022-02-06 10:40:42 +0100
categories: jekyll
tags: github cicd cloud
author: Tom Bosmans
---
I tend to suffer from the "if you have a hammer, everything starts to look like a nail" syndrome.
So I started off with an Ansible deployment of this very site.

That works just fine (I build the site locally, zip it, transfer it to my webserver, unzip and do an update of the site using rsync between 2 local directories).
It's included in my nginx deployment playbook.
Actually now that I write it down, I realise I could skip the zip-transfer-unzip step and should just rsync directly...

Anyway.

So it's a little complicated at the moment, since I have to manually run the Ansible playbook when I'm done editing.

Enter Github actions.




<!-- [Link]({{ site.baseurl }}{% link _posts/2012-11-30-3.-install-tivoli-directory-server.md %} "Install Tivoli Directory server"). -->