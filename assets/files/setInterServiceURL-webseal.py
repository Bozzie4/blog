###########################
#
# Script to update the href locations for all applciations
#	
#	./wsadmin.sh -lang jython -f /<path>/setinterServiceURL-webseal.py
#	2012-07-03	Tom Bosmans (tom.bosmans@be.ibm.com)
#
###########################

webserveraddresshttp="http://portal.company.com" 
webserveraddresshttps="https://portal.company.com" 
interserviceaddress="https://internal.loadbalancer.address" 
cookieName="JSESSIONID_IC"

serviceNames = ['activities','bookmarklet','blogs','communities','dogear','personTag','profiles','homepage','search','wikis','files','news','opensocial','mobile','forums','moderation','metrics','webresources','oauth','help','mediaGallery','microblogging','oauthprovider']

print '** Updating LC Config xml **'
execfile("connectionsConfig.py")
LCConfigService.checkOutConfig("D:\\temp", AdminControl.getCell())


#Dynamic hosts - WebSeal
LCConfigService.updateConfig("dynamicHosts.enabled","true") 	
LCConfigService.updateConfig("dynamicHosts.href",webserveraddresshttp) 
LCConfigService.updateConfig("dynamicHosts.ssl_href",webserveraddresshttps)
#This should be in the script where the cookie name is changed, really ::: THIS DOES NOT WORK ::: CHANGE MAUNALLY
#LCConfigService.updateConfig("sessionCookies",cookieName)


for serviceName in serviceNames:
	print '** Updating parameters for '+ serviceName + ' **'
 	LCConfigService.updateConfig(serviceName+".href",webserveraddresshttp)
 	LCConfigService.updateConfig(serviceName+".ssl.href",webserveraddresshttps)
	LCConfigService.updateConfig(serviceName+".interService.href",interserviceaddress)

LCConfigService.checkInConfig()


print '******* DONE *********'

print '** Updating Files and wikis **'
execfile("filesAdmin.py") 
FilesConfigService.checkOutConfig("D:/temp", AdminControl.getCell()) 

print "************************************" 
print " Initial Files configuration :" 
FilesConfigService.showConfig() 
print "************************************" 
FilesConfigService.updateConfig("download.modIBMLocalRedirect.enabled","true") 
FilesConfigService.updateConfig("download.modIBMLocalRedirect.hrefPathPrefix","/filesdata") 

print "************************************" 
print " New Files configuration :" 
FilesConfigService.showConfig() 
print "************************************" 
FilesConfigService.checkInConfig() 
print "************************************"

execfile("wikisAdmin.py") 
WikisConfigService.checkOutConfig("D:/temp", AdminControl.getCell()) 
print " Initial Wikis configuration :" 
#WikisConfigService.showConfig() 
print "************************************" 
WikisConfigService.updateConfig("download.modIBMLocalRedirect.enabled","true") 
WikisConfigService.updateConfig("download.modIBMLocalRedirect.hrefPathPrefix","/wikisdata") 
print "************************************" 
print " New Wikis configuration :" 
#WikisConfigService.showConfig() 
print "************************************" 
WikisConfigService.checkInConfig() 

print "*********   DONE          **********" 
print "************************************" 
print "Sync nodes ..."
AdminNodeManagement.syncActiveNodes()

