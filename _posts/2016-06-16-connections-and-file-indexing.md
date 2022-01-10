---
layout: post
title:  "Connections and file indexing"
date:   2016-06-16 15:36:39 +0100
categories: connections
tags: connections-5.5 stellent exporter linux connections
author: Tom Bosmans
---
The Stellent code that handles extracting content from the files in Connections , relies on an old version of libstdc++.so .  
  
It relies on `libstdc++.so.5`, while for instance on SLES 12, this is replaced with `libstdc++.so.6`.  
  
It may not be immediately apparent that this is the problem.  
  
If you use ExportTest.sh , you get a java error, which can throw you off. So use the "exporter" directly, when in doubt.  
Check this older blog post, that is about the same problem (but then in Sametime). [Installation of Sametime Meeting Server]({{ site.baseurl }}{% link _posts/2014-01-14-installation-sametime-9-on-linux-the-meeting-server-updated.md %} "installation-sametime-9-on-linux-the-meeting-server-updated")  
  
It also explains how to verify your search indexing settings.  