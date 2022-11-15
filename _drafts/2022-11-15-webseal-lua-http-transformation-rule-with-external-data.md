---
layout: post
title:  "WebSEAL LUA http transformation rules with external data"
date: 2022-10-12 12:50:00 +0100
categories: isva
tags: isam isva webseal lua ibm
author: Tom Bosmans
---

With IBM Security Verify Access 10.0.4 came the possibility to use LUA scripting for HTTP Transformation rules, in addition to the existing XML HTTP Transformation rules.

This is a huge improvement!
Creating transformations using LUA scripts is a lot more intuitive than the XML transformation rules, and there's also new possiblities coming with the LUA transformation rules.

You can now also modify the body of the http response, and it's possible to connect to external sources during the execution of a transformation rule.

# Documentation
The ISVA WebSEAL documentation itself is limited, but there's more examples at these locations:

- IBM-Security's Github : <https://github.com/IBM-Security/isam-support/tree/master/config-example/webseal/http-transformations>
- IAG documentation : <https://docs.verify.ibm.com/gateway/docs/tasks-http-transformations>).

# Lua transformation rule using http.requests

There's a c


This Message Is From an External Sender
This message came from outside your organization.
LUA remote configuratie concept

Configuratie

Dit is een voorbeeld rule, waarbij de configuratie ( in dit geval een json bestand met een json array, bestaande uit dictionary).

[
{"url": "index.html"},
{"url": "testerdetest"} 
]
 

Dit bestand zou op een externe webserver gehost kunnen worden.  In dit voorbeeld, wordt de configuratie gewoon gehost op de eigen WebSEAL instance.

Dat zou dan toelaten dan een derde partij zelf bepaalt voor welke urls de transformation rule uitgevoerd moet worden.  Wijzigingen zijn ook onmiddellijk actief, en er is geen herstart nodig van WebSEAL.

 

Er is ook een redis-lua module, die de configuratie uit Redis kan lezen.  Indien Redis in de mix toegevoegd wordt, is dat waarschijnlijk een betere oplossing. 

De derde partij moet dan toegang krijgen tot Redis om de afgesproken key-value pairs te beheren.

 

URLs

Deze triggert de transformation rule

http://172.18.254.185/isam/index.html

 

Er gebeurt verder niks (zichtbaars), dus je kan via de trace setting pdweb.http.transformation (minimum op 5 zetten), de debug output bekijken.




 

## Transformation rule


 
````lua
local request = require "http.request"
local cjson = require "cjson"
 
local configuri = "https://@HOSTNAME@/requestmatch.json"
local headers, stream = assert(request.new_from_uri(configuri):go())
 
if (headers == nil) or (not headers) then
    Control.returnErrorPage( "1. Could not load configuration data from: "..configuri )
    return
end
 
local body = assert(stream:get_body_as_string())
 
if headers:get ":status" ~= "200" then
    Control.returnErrorPage( "2. http error during loading of: "..configuri )
    return
end
 
if (body == nil) or (not body) then
    Control.returnErrorPage( "3. http error during loading of: "..configuri )
    return
end
 
Control.trace(5, string.format(body))
 
local thejsonbody = cjson.decode(body)
 
local req = HTTPRequest.getURL()
 
for i,v in ipairs(thejsonbody) do
 
    Control.trace(5, "Access url table element : "..v["url"])
 
    if string.find(req, v["url"]) then
        HTTPRequest.setHeader("X-LUA-Processed", "Tom Bosmans")
        Control.trace(5, "Found match "..req)
    end
end
````


## WebSeal configuration

Add the

````
loadfromhttp = load_from_http.lua

[http-transformations:loadfromhttp]
request-match = request:* /isam/*
````



Er zijn hier 2 uitdagingen:

performantie :  de lua transformation rules gebruiken geen cache, dus voor elk request (zie request-match) wordt de opnieuw configuratie gedownload
beschikbaarheid : er is een afhankelijkheid van de webserver waar de configuratie op gehost wordt.
 

Error page

Ik heb een custom error page toegevoegd (errors/c/38b9a4b2.html), door middel van `%FAILREASON%` macro kan je dan de foutboodschap die je zelf genereert via Control.returnErrorPage tonen.

 

<html>
<head>
    <title>ERROR during transformation</title>
</head>
<body>
 
<h1>Error during execution of a transformation rule</h1>
 
%FAILREASON%
</body>
</html>
 

 

 

 

 


````

````

It literally took me 2 days to realize what was happening - I couldn't find anything on the internet.
The ` -*- coding: utf-8 -*-` shebang should have pointed me in the right direction in hindsight ....

So I removed the `enable_plugins` line again, and all was well.

The reason is that AAP and ansible-navigator don't process inventories the same way - in ansible-navigator, it uses the inventory file I am using but on Tower and AAP, there is probably a script that retrieves the inventory information from Tower/AAP !

# Vaults

One big drawback of ansible-navigator with an execution environment, is that prompts and interactions are not possible.
I didn't immediately realize this was true for vaults as well !

So on AAP, there's a process that gets passed the Vault credential from the configuration , and everything works fine.
However, running this locally with ansible-navigator, no such solution exists, and we're confined to using workarounds ...

The documentation proposes 2 solutions : <https://ansible-navigator.readthedocs.io/en/latest/faq/#how-can-i-use-a-vault-password-with-ansible-navigator>. 

I use this approach (using the --vault-id parameter):

I create a `vault_password.sh` file in the root project/playbook directory and make it executable:
````bash

````

Then, I set the actual Vault password I want to use in the environment variable.
The HISTCONTROL environment variable is set to ignoreboth, to NOT put commands preceded by a space (` `) in the command history. 

````

````

Since ansible-navigator passes all environment variables to the execution environment, 
this will also be available in the container image.

The `--vault-id` parameter can then be used to retrieve the vault password.
````bash
ansible-navigator run playbook.yml -i inventory/inventory1/ --vault-id "vault_password.sh"
```` 

This also works with an actual vault-id, for instance DEV:
````bash
ansible-navigator run playbook.yml -i inventory/inventory1/ --vault-id "DEV@vault_password.sh"
```` 

And this also works with good old `ansible-playbook`:
````bash
ansible-playbook playbook.yml -i inventory/inventory1/ --vault-id "DEV@vault_password.sh"
````

Again, in AAP, this just works (with vault credentials from AAP).



<!-- [Link]({{ site.baseurl }}{% link _posts/2012-11-30-3.-install-tivoli-directory-server.md %} "Install Tivoli Directory server"). -->