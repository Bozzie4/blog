---
layout: post
title:  "content-security-policy with nonce in ISAM/ISVA for junction cookie"
date:   2021-03-16 15:16:18 +0100
categories: isva
---
# Nonce
I was trying to implement CSP in ISAM, specifically to add nonce protection for my client-side javascript
       code.
This is specifically for Infomap authentication policies.
The mechanism is as follows :
- add a header that includes a nonce (a random value that is different for every page)
- add the nonce to the script tags

I implemented this by generating a random value in the mapping rule for
       the infomap. I choose a 13 characters random string for no particular
       reason. Ideally, you'd make sure the nonce is unique and you would also
       verify it's unique (server-side).&nbsp; <br/></div>
      <div><br/></div>
      <div>
       <pre class="c-mrkdwn__pre" data-stringify-type="pre"
            style="box-sizing: inherit; margin: 4px 0px; padding: 8px; --saf-0:rgba(var(--sk_foreground_low,29,28,29),0.13); font-size: 12px; line-height: 1.50001; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: break-word; word-break: normal; tab-size: 4; font-family: Monaco, Menlo, Consolas, ">// generate a nonce<br
               style="box-sizing: inherit;">var templateNonce = OAuthMappingExtUtils.generateRandomString(13);<br
               style="box-sizing: inherit;">macros.put("<strong>@TEMPLATENONCE@</strong>", templateNonce);<br/></pre>
      </div>
      <div><br/></div>
      <div>Then , in the html page for the Infomap, I add a header:</div>
      <div><br/></div>
      <div><br/></div>
      <div><pre class="c-mrkdwn__pre" data-stringify-type="pre"
                style="box-sizing: inherit; margin: 4px 0px; padding: 8px; --saf-0:rgba(var(--sk_foreground_low,29,28,29),0.13); font-size: 12px; line-height: 1.50001; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: break-word; word-break: normal; tab-size: 4; font-family: Monaco, Menlo, Consolas, "><%<br/>templateContext.response.setHeader("Content-Security-Policy","default-src
 'self'; script-src 
'nonce-"+templateContext.macros&#91;"<strong>@TEMPLATENONCE@</strong>"&#93;+"';");<br/>%><br/></pre>
      </div>
      <div align="left"><p>Every script tag then needs to include a nonce.</p>
       <p>script type="text/javascript" nonce="@TEMPLATENONCE@"</p>
       <p><br/></p>
       <h1>Hash</h1>
       <p>To accomodate the piece of code that's added for the IV_JCT cookie, you can generate a sha256 hash value.</p>
       <p><br/></p>
       <pre class="c-mrkdwn__pre" data-stringify-type="pre"
            style="box-sizing: inherit; margin: 4px 0px; padding: 8px; --saf-0:rgba(var(--sk_foreground_low,29,28,29),0.13); font-size: 12px; line-height: 1.50001; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: break-word; word-break: normal; tab-size: 4; font-family: Monaco, Menlo, Consolas, "><script
               type="text/javascript"><br />/*<!&#91;CDATA&#91;*/ document.cookie = "IV_JCT=%2Fmga; path=/; secure";<br />/*&#93;&#93;>*/ <br /></script>SCRIPT type="text/javascript"<br/>/*>!&#91;CDATA&#91;*/ <br/>document.cookie = "IV_JCT=%2Fmga; path=/; secure";<br/>/*&#93;&#93;<>*/ <br/>/>SCRIPT</pre>
       <p><br/></p>
       <p>The hash value for the piece of javascript code is the same for everyone using ISAM, so you could add it to
        all your WebSeal junctions (if they use -j).</p>
       <p><br/></p>
       <p>To generate it, you need to copy all the code (including comments, whitespace, tabs, carriage returns and what
        else) , put it in a file and generate the hash:</p>
       <p><br/></p>
       <p>cat test.js | openssl sha256 -binary | openssl base64<br/></p>
       <pre class="c-mrkdwn__pre" data-stringify-type="pre"
            style="box-sizing: inherit; margin: 4px 0px; padding: 8px; --saf-0:rgba(var(--sk_foreground_low,29,28,29),0.13); font-size: 12px; line-height: 1.50001; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: break-word; word-break: normal; tab-size: 4; font-family: Monaco, Menlo, Consolas, "
            courier="" new
       ",="" monospace="" !important;="" border:="" 1px="" solid="" var(--saf-0);="" border-radius:="" 4px;=""
       background:="" rgba(var(--sk_foreground_min,29,28,29),0.04);="" counter-reset:="" list-0="" 0="" list-1=""
       list-2="" list-3="" list-4="" list-5="" list-6="" list-7="" list-8="" list-9="" 0;="" color:="" rgb(29,="" 28,=""
       29);="" font-style:="" normal;="" font-variant-caps:="" font-weight:="" 400;="" letter-spacing:="" orphans:=""
       2;="" text-align:="" left;="" text-indent:="" 0px;="" text-transform:="" none;="" widows:="" word-spacing:=""
       -webkit-text-stroke-width:="" text-decoration-thickness:="" initial;="" text-decoration-style:=""
       text-decoration-color:="" initial;"="">1ICPqU0KcyH0XeAruG+H5+h7JCqchnCGp1SD7g5JON8=</pre><p><br/></p>
       <p>Precede it with "sha256-" and add to the header:<br/></p>
       <pre class="c-mrkdwn__pre" data-stringify-type="pre"
            style="box-sizing: inherit; margin: 4px 0px; padding: 8px; --saf-0:rgba(var(--sk_foreground_low,29,28,29),0.13); font-size: 12px; line-height: 1.50001; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: break-word; word-break: normal; tab-size: 4; font-family: Monaco, Menlo, Consolas, "
            courier="" new
       ",="" monospace="" !important;="" border:="" 1px="" solid="" var(--saf-0);="" border-radius:="" 4px;=""
       background:="" rgba(var(--sk_foreground_min,29,28,29),0.04);="" counter-reset:="" list-0="" 0="" list-1=""
       list-2="" list-3="" list-4="" list-5="" list-6="" list-7="" list-8="" list-9="" 0;="" color:="" rgb(29,="" 28,=""
       29);="" font-style:="" normal;="" font-variant-caps:="" font-weight:="" 400;="" letter-spacing:="" orphans:=""
       2;="" text-align:="" left;="" text-indent:="" 0px;="" text-transform:="" none;="" widows:="" word-spacing:=""
       -webkit-text-stroke-width:="" text-decoration-thickness:="" initial;="" text-decoration-style:=""
       text-decoration-color:="" initial;"=""><%<br style="box-sizing: inherit;">templateContext.response.setHeader("Content-Security-Policy","default-src
       'self'; script-src 'nonce-"+templateContext.macros&#91;"@TEMPLATENONCE@"&#93;+"' '<strong>sha256-1ICPqU0KcyH0XeAruG+H5+h7JCqchnCGp1SD7g5JON8=</strong>';");<br
               style="box-sizing: inherit;">%></pre>
       <pre><script type="text/javascript" nonce="<strong>@TEMPLATENONCE@</strong>"><br /><br /></pre><p>There's no "nonce" attribute in sight, and there's no way to add it today.</p><p><br /></p><h1>Hash</h1><p>The other way to add scripts to the script-src tag, is by using a sha256 hash.</p><p>You
 need to generate a hash by taking all the text between the 'script' tags - <strong>including all carriage returns, spaces, tabs and</strong><strong> whatnot</strong>.</p><p><br /></p><p>I paste that text into a text file, and then use openssl to generate the hashes.<br /></p><p><br /></p><pre><span style="color: rgb(29, 28, 29); font-family: Slack-Lato, appleLogo, sans-serif; font-size: 15px; font-style: normal; font-variant-ligatures: common-ligatures; font-variant-caps: normal; font-weight: 400; letter-spacing: normal; orphans: 2; text-align: left; text-indent: 0px; text-transform: none; white-space: normal; widows: 2; word-spacing: 0px; -webkit-text-stroke-width: 0px; background-color: rgb(255, 255, 255); text-decoration-thickness: initial; text-decoration-style: initial; text-decoration-color: initial; display: inline !important; float: none;">cat test.js | openssl sha256 -binary | openssl base64</span></pre><p><br /></p><p>The result is always 1ICPqU0KcyH0XeAruG+H5+h7JCqchnCGp1SD7g5JON8=<br /></p><p><br /></p><p>Now simply add this hash to the content-security-policy header, preceded by "sha256-".<br /></p><p><br /></p><pre class="c-mrkdwn__pre" data-stringify-type="pre" style="box-sizing: inherit; margin: 4px 0px; padding: 8px; --saf-0:rgba(var(--sk_foreground_low,29,28,29),0.13); font-size: 12px; line-height: 1.50001; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: break-word; word-break: normal; tab-size: 4; font-family: Monaco, Menlo, Consolas, "><%<br style="box-sizing: inherit;">templateContext.response.setHeader("Content-Security-Policy","default-src 'self'; script-src 'nonce-"+templateContext.macros&#91;"@TEMPLATENONCE@"&#93;+"' <strong>'sha256-1ICPqU0KcyH0XeAruG+H5+h7JCqchnCGp1SD7g5JON8='</strong>;");<br style="box-sizing: inherit;">%></pre><pre><br /><br /><br /></pre></div></script></pre>
      </div>