---
layout: post
title:  "Domino 9 setup for Sametime - manual"
date:   2014-01-13 12:38:53 +0100
categories: sametime
tags: linux domino setup sametime
author: Tom Bosmans
---
Start the setup program :  

    su - notes  
    /opt/ibm/domino/bin/server  
  
If you want to use the remote listener setup, start the server like this :  

    su - notes  
    /opt/ibm/domino/bin/server --listen  
 
![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M2.jpg)  

Click next

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M3.jpg)  

Select "first server". You should always put your Sametime servers in a separate domain from your production Notes (mail or application) servers as a best practice.  
Click Next.

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M4.jpg)  

Give your server a name. It helps to use the same name as the short dns hostname for your server. This makes resolving the (Domino) server name easier.  
In my case, my FQDN is `stcommunity.tb.issc.com`, so the shortname is `stcommunity`. I use that for my Sametime server.

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M5.jpg)

Choose and Organization name and a Certifier password. Use a random, difficult password. There's tools available that provide just that (eg. Keepass).  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M6.jpg)  

Keep the Domain name the same as your Organization name (not required, just a recommendation).  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M7.jpg)  

Create a Domino Administrator. Save it to your machine as well, so you can delete it from names.nsf as soon as possible.  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M8.jpg)  

Click Customize to set up the services.  
  
![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M9.jpg)  

Deselect everything, except the required services (Database replicator, Mail Router, Agent Manager, Administration Process) and HTTP server.  
Click OK and Next.  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M10.jpg)  

Setup the networking, I do not change anything here at this moment, although you should encrypt the port trafic here.  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M11.jpg)  

Accept the defaults  
Click Next  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M12.jpg)  

Click "Setup"  

![Image:Domino 9 setup for Sametime - manual](/assets/img/domino9/setup_M13.jpg)  

The configuration finishes, and you can click "Finish".  
  
Now setup the server to automatically start.

See this link for setting up autostart: [Domino 9 silent setup]({{ site.baseurl }}{% link _posts/2014-01-13-domino-9-setup-for-sametime-silent-setup.md %} "Domino 9 silent setup")