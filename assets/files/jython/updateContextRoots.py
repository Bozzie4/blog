###########################
#
# Script to update Context Root for all Connections modules
#
#	2012-08-08	Tom Bosmans (tom.bosmans@be.ibm.com) 	Added application connections.info.war 
#	2013-08-07	Tom Bosmans (tom.bosmans@be.ibm.com) 	Modified to include all applications, and updated for V4.5
###########################

newContextRoot = "/connections"

print '** Changing context root for WebModules in Activities **'
print '   ' + newContextRoot + '/activities'
AdminApp.edit('Activities', '[  -CtxRootForWebMod [[ "Activities Web UI" oawebui.war,WEB-INF/web.xml  '+newContextRoot+'/activities ]]]' )
AdminApp.edit('Activities', '[  -CtxRootForWebMod [[ "Quickr_Document_Picker" qkr.docpicker.war,WEB-INF/web.xml '+newContextRoot+'/activities/quickrpicker ]]]' )

print '** Changing context root for WebModules in Blogs **'
print '   ' + newContextRoot + '/blogs'
AdminApp.edit('Blogs', '[  -CtxRootForWebMod [[ "Roller Weblogger" blogs.war,WEB-INF/web.xml '+newContextRoot+'/blogs ]]]' )

print '** Changing context root for WebModules in Common **'
# Note that the default context root is already connections here.
print '   ' + newContextRoot + '/common/resources'
AdminApp.edit('Common', '[  -CtxRootForWebMod [[ connections.web.resources.war connections.web.resources.war,WEB-INF/web.xml ' + newContextRoot + '/common/resources ]]]' )
print '   ' + newContextRoot + '/common/bookmarklet'
AdminApp.edit('Common', '[  -CtxRootForWebMod [[ "Multiple Bookmark" lc-bookmarklet.war,WEB-INF/web.xml ' + newContextRoot + '/common/bookmarklet ]]]' )
print '   ' + newContextRoot + '/common/oauth'
AdminApp.edit('Common', '[  -CtxRootForWebMod [[ lc.oauth.provider.web.war lc.oauth.provider.web.war,WEB-INF/web.xml ' + newContextRoot + '/common/oauth ]]]' )
print '   ' + newContextRoot + '/common'
AdminApp.edit('Common', '[  -CtxRootForWebMod [[ connections.info.war connections.info.war,WEB-INF/web.xml ' + newContextRoot + '/common ]]]' )

print '** Changing context root for WebModules in Communities **'
print '   ' + newContextRoot + '/communities'
AdminApp.edit('Communities', '[  -CtxRootForWebMod [[ "Communities Web UI" comm.web.war,WEB-INF/web.xml '+newContextRoot+'/communities ]]]' )
AdminApp.edit('Communities', '[  -CtxRootForWebMod [[ "Calendar" calendar.war,WEB-INF/web.xml '+newContextRoot+'/communities/calendar ]]]' )
AdminApp.edit('Communities', '[  -CtxRootForWebMod [[ "RelatedCommunity" recomm.web.war,WEB-INF/web.xml '+newContextRoot+'/communities/recomm ]]]' )

print '** Changing context root for WebModules in Bookmarks **'
print '   ' + newContextRoot + '/dogear'
AdminApp.edit('Dogear', '[  -CtxRootForWebMod [[ "Dogear Application" dogear.webui.war,WEB-INF/web.xml '+newContextRoot+'/dogear ]]]' )

print '** Changing context root for WebModules in Files **'
print '   ' + newContextRoot + '/files'
AdminApp.edit('Files', '[  -CtxRootForWebMod [[ "files.web.war" files.web.war,WEB-INF/web.xml '+newContextRoot+'/files ]]]' )

print '** Changing context root for WebModules in Forums **'
print '   ' + newContextRoot + '/forums'
AdminApp.edit('Forums', '[  -CtxRootForWebMod [[ "Discussion Forum Web UI" forum.web.war,WEB-INF/web.xml '+newContextRoot+'/forums ]]]' )

print '** Changing context root for WebModules in Help **'
print '   ' + newContextRoot + '/help'
AdminApp.edit('Help', '[  -CtxRootForWebMod [[ "iehs.war" iehs.war,WEB-INF/web.xml '+newContextRoot+'/help ]]]' )

print '** Changing context root for WebModules in Homepage **'
print '   ' + newContextRoot + '/homepage'
AdminApp.edit('Homepage', '[  -CtxRootForWebMod [[ "Homepage" homepage.war,WEB-INF/web.xml '+newContextRoot+'/homepage ]]]' )

print '** Changing context root for WebModules in Metrics **'
print '   ' + newContextRoot + '/metrics'
AdminApp.edit('Metrics', '[  -CtxRootForWebMod [[ "lc.metrics.ui.war" lc.metrics.ui.war,WEB-INF/web.xml '+newContextRoot+'/metrics ]]]' )
AdminApp.edit('Metrics', '[  -CtxRootForWebMod [[ "lc.metrics.events.war" lc.metrics.events.war,WEB-INF/web.xml '+newContextRoot+'/metrics/service ]]]' )


print '** Changing context root for WebModules in Mobile **'
print '   ' + newContextRoot + '/mobile'
AdminApp.edit('Mobile', '[  -CtxRootForWebMod [[ "Mobile Web" mobile.web.war,WEB-INF/web.xml '+newContextRoot+'/mobile ]]]' )

print '** Changing context root for WebModules in MobileAdmin **'
# Strange : is mobileAdmin oob
print '   ' + newContextRoot + '/mobileAdmin'
AdminApp.edit('Mobile Administration', '[  -CtxRootForWebMod [[ "mobile.admin.web" mobile.admin.war,WEB-INF/web.xml '+newContextRoot+'/mobileAdmin ]]]' )

print '** Changing context root for WebModules in Moderation **'
print '   ' + newContextRoot + '/moderation'
AdminApp.edit('Moderation', '[  -CtxRootForWebMod [[ "sn.moderation.ui.war" sn.moderation.ui.war,WEB-INF/web.xml '+newContextRoot+'/moderation ]]]' )
AdminApp.edit('Moderation', '[  -CtxRootForWebMod [[ "sn.moderation.proxy.war" sn.moderation.proxy.war,WEB-INF/web.xml '+newContextRoot+'/moderation/proxy ]]]' )

print '** Changing context root for WebModules in News **'
print '   ' + newContextRoot + '/news'
AdminApp.edit('News', '[  -CtxRootForWebMod [[ "News Aggregation service" news.web.war,WEB-INF/web.xml '+newContextRoot+'/news ]]]' )

print '** Changing context root for WebModules in Profiles **'
print '   ' + newContextRoot + '/profiles'
AdminApp.edit('Profiles', '[  -CtxRootForWebMod [[ "Profiles" lc.profiles.app.war,WEB-INF/web.xml '+newContextRoot+'/profiles ]]]' )
AdminApp.edit('Profiles', '[  -CtxRootForWebMod [[ "Search Seedlist Servlet" lc.profiles.seedlist.war,WEB-INF/web.xml '+newContextRoot+'/profiles/seedlist ]]]' )

print '** Changing context root for WebModules in Search **'
print '   ' + newContextRoot + '/search'
AdminApp.edit('Search', '[  -CtxRootForWebMod [[ "Search" search.war,WEB-INF/web.xml '+newContextRoot+'/search ]]]' )

print '** Changing context root for WebModules in WebSphereOauth20SP **'
print '   ' + newContextRoot + '/oauth2'
AdminApp.edit('WebSphereOauth20SP', '[  -CtxRootForWebMod [[ "com.ibm.oauth.test.war" WebSphereOauth20SPWeb.war,WEB-INF/web.xml '+newContextRoot+'/oauth2 ]]]' )

print '** Changing context root for WebModules in WidgetContainer **'
# Original /connections/opensocial
AdminApp.edit('WidgetContainer', '[  -CtxRootForWebMod [[ "IBM CRE OpenSocial Application" lc.shindig.serverapi.war,WEB-INF/web.xml '+newContextRoot+'/common/opensocial ]]]' )

print '** Changing context root for WebModules in wikis **'
print '   ' + newContextRoot + '/wikis'
AdminApp.edit('Wikis', '[  -CtxRootForWebMod [[ "wikis.web.war" wikis.web.war,WEB-INF/web.xml '+newContextRoot+'/wikis ]]]' )


print '** Changing context root for WebModules in connectionsProxy **'
# original /connections/proxy
print '   ' + newContextRoot + '/common/proxy'
AdminApp.edit('connectionsProxy', '[  -CtxRootForWebMod [[ "LC Common Proxy" lc.common.proxy.war,WEB-INF/web.xml '+newContextRoot+'/common/proxy ]]]' )


# Save everything
print '******* SAVING ... *********'
AdminConfig.save()


print '** Updating LC Config xml **'
execfile("connectionsConfig.py")
LCConfigService.checkOutConfig("D:\Temp", AdminControl.getCell())

LCConfigService.updateConfig("activities.href.prefix", newContextRoot +"/activities")
LCConfigService.updateConfig("bookmarklet.href.prefix", newContextRoot +"/common/bookmarklet")
LCConfigService.updateConfig("blogs.href.prefix", newContextRoot +"/blogs")
LCConfigService.updateConfig("communities.href.prefix", newContextRoot +"/communities")
LCConfigService.updateConfig("dogear.href.prefix", newContextRoot +"/dogear")
LCConfigService.updateConfig("personTag.href.prefix", newContextRoot +"/profiles/ibm_semanticTagServlet")
LCConfigService.updateConfig("profiles.href.prefix", newContextRoot +"/profiles")
LCConfigService.updateConfig("homepage.href.prefix", newContextRoot +"/homepage")
LCConfigService.updateConfig("search.href.prefix", newContextRoot +"/search")
LCConfigService.updateConfig("wikis.href.prefix", newContextRoot +"/wikis")
LCConfigService.updateConfig("files.href.prefix", newContextRoot +"/files")
LCConfigService.updateConfig("news.href.prefix", newContextRoot +"/news")
LCConfigService.updateConfig("opensocial.href.prefix", newContextRoot +"/common/opensocial")
LCConfigService.updateConfig("connectionsmail.href.prefix", newContextRoot +"/common/resources/socmail-client")
LCConfigService.updateConfig("mobile.href.prefix", newContextRoot +"/mobile")
LCConfigService.updateConfig("forums.href.prefix", newContextRoot +"/forums")
LCConfigService.updateConfig("moderation.href.prefix", newContextRoot +"/moderation")
LCConfigService.updateConfig("metrics.href.prefix", newContextRoot +"/metrics")
LCConfigService.updateConfig("cognos.href.prefix", newContextRoot +"/cognos")
LCConfigService.updateConfig("webresources.href.prefix", newContextRoot +"/common/resources")
LCConfigService.updateConfig("oauth.href.prefix", newContextRoot +"/common/oauth")
LCConfigService.updateConfig("help.href.prefix", newContextRoot +"/help")
LCConfigService.updateConfig("mediaGallery.href.prefix", newContextRoot +"/news/widgets/lw")
LCConfigService.updateConfig("microblogging.href.prefix", newContextRoot +"/common/opensocial")
LCConfigService.updateConfig("deploymentConfig.href.prefix", newContextRoot +"/common")
LCConfigService.updateConfig("oauthprovider.href.prefix", newContextRoot +"/oauth2")


LCConfigService.checkInConfig()

print '******* DONE *********'
print 'Note: WebSphere plugins need to be re-generated and re-populated !'

