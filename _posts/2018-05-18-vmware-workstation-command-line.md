---
layout: post
title:  "VMWare Workstation command line"
date:   2018-05-18 10:11:38 +0100
categories: vmware
tags: vmware vmrun
author: Tom Bosmans
---
Get a list of running virtual machines

    vmrun list  

Use that output to get the ip address of that guest.

    vmrun getGuestIPAddress /run/media/tbosmans/fast/Connections_6_ICEC/Connections_6.vmx  

(note that this particular call is pretty buggy, and does not return the correct IP address if you have multiple interfaces : [https://github.com/vmware/open-vm-tools/issues/93](https://github.com/vmware/open-vm-tools/issues/93) ... still, it can be pretty useful)  
  
You can run any command in the guest, as long as you authenticate properly (-gu \-gp )  

So for instance, this command lists all running processes, and you can use the output to actually do something with these processes in a next step (eg. kill them)  
  
    vmrun -gu root -gp listProcessesInGuest /run/media/tbosmans/fast/Connections_6_ICEC/Connections_6.vmx  
  
You can also run any command using that mechanism.  
