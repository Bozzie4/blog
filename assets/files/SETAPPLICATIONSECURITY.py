#
#    Set application security roles on connections apps
#    
#    
#
#    2012-08-09    Tom Bosmans (tom.bosmans@be.ibm.com)
#    2012-08-13     Tom Bosmans - updated all admin roles to include connections, and all widget-admin roles
#    The option takes these parms;
#    2013-05-28     Tom Bosmans - made the script generic, using a properties file
#    2014-03-27    Tom Bosmans - fixed 2 errors : (1)multiple users where not added correctly, (2)syntax error in if/else statement
#	2014-12-09	Tom  Bosmans - updated to work with an environment variable ...
#    export APPLICATIONSECURITYINPUTFILE=/tmp/inputfile.txt
#    ./wsadmin.sh -lang jython -username -password -f //SETAPPLICATIONSECURITY.py
#    
#    Role name - "role"
#    Everyone - yes/no
#    All Authenticated - yes/no
#    Mapped users - "user1|user2"
#    ( one/more users separated with a '|'
#    Mapped groups - "group1|group2"
#    ( one/more groups separated with a '|'
#    AllAuthenticated in trusted realms    - yes/no
#    MappedUserAccessIDs
#    MappedGroupAccessIds

#Use this script to map users to any Registry Services-specific roles
#AdminApp.edit(AppName, '[-MapRolesToUsers [[Role Everyone AllAuthenticated MappedUsers MappedGroups AllAuthenticatedInTrustedRealms MappedUsersAccessIDs MappedGroupsAccessIDs]]]')
#AdminConfig.save()

print "*******************"
import sys
import java.lang.System as system
import os
# This line controls whether the updateAccessIDs is executed.  This requires the users and groups to exist in the directory!
# use 1 or 0 (yes/no)
doUpdateAccessIDs = 0
aclfilename=os.environ['APPLICATIONSECURITYINPUTFILE']
if aclfilename == "":
    raise Exception("YOU MUST PROVIDE THE FULL FILEPATH TO THE ACL FILE through the environment variable APPLICATIONSECURITYINPUTFILE")
    sys.exit


#aclfilename =  sys.argv[0]
print "Using "+aclfilename
if not os.path.exists( aclfilename ):
    raise Exception(aclfilename + " does not exist.  Exiting.")
    sys.exit

lineSeparator = system.getProperty('line.separator')

accesscontrolfile = open( aclfilename , 'r')
accesscontrolfile.seek(0)
#Empty dictionary
aclDict = {}
#Empty dictionary to contain the commands
commandDict = {}

for aclline in accesscontrolfile.readlines():
    if aclline.startswith("#"):
        #comments - skip
        print aclline.rstrip()
    elif aclline.strip() == "":
        #SKIP empty lines        
        print ""
    else:
        print aclline.rstrip()
        aclentry = aclline.rstrip().split("=")
        if len(aclDict) < 1:
            #print "new dictionary"
            aclDict[aclentry[0]] = aclentry[1].rstrip()
        else:
            if  aclDict.has_key(aclentry[0]):
                existingValue = aclDict[aclentry[0]]
                #print "existing " + existingValue
                aclDict[aclentry[0]] = existingValue  + ";" + aclentry[1]
            else:
                aclDict[aclentry[0]] = aclentry[1]

accesscontrolfile.close()
#now everything is loaded in a dictionary

#print "dictionary:"
#print "***********"
#for v in aclDict.keys():
#    print v + " : " + aclDict.get(v,"Not found")

# Loop the dictionary
for v in aclDict.keys():
    splitV = v.rstrip().split(";")
    # splitV now contains an array, with the first the appname+role and the second value, the individual values to set
    # we'd need to build the command
    appName = splitV[0].split(".")[0]
    appRole = splitV[0].split(".")[1]
    groups = ""
    users = ""
    allAuth = "no"
    everyone = "no"
    print "*******************************************"
    print "AppName: " + appName + " Role: " + appRole
    print "*******************************************"
    for entry in aclDict.get(v,"Not found").split(";"):
        splitEntry = entry.split(".")
        if splitEntry[0] == "group":
            print "group - " + splitEntry[1]
            if groups == "":
                groups = splitEntry[1]
            else:
                groups = groups+"|"+splitEntry[1]
        elif splitEntry[0] == "user":
            print "user - " + splitEntry[1]
            if users == "":
                users = splitEntry[1]
            else:
                users = users+"|"+splitEntry[1]
        elif splitEntry[0] == "special":
            #print "special - " + splitEntry[1]
            if splitEntry[1] == "AllAuthenticated":
                allAuth = "yes"
            if splitEntry[1] == "Everyone":
                 everyone = "yes"
        else:
            print "*************"
            print " WARNING : UNKNOWN TYPE " + splitEntry[0] + " , Please check your syntax"
            print "*************"

    #command = '[-MapRolesToUsers [[ "' + appRole + '" ' + everyone + ' '+ allAuth +' "' + users + '" "'+groups+'" "" "" "" ]]]'
    #command = '[ "' + appRole + '" ' + everyone + ' '+ allAuth +' "' + users + '" "'+groups+'" "" "" "" ]'
    command = '[ "' + appRole +'" ' + everyone + ' '+ allAuth +' ' + users + ' '+groups+' "" "" "" ]'
    
    #print command
    
    #AdminApp.edit(appName,command)


    # note that this next line will cause errors if the users do not exist !!!!!
    #if doUpdateAccessIDs:
    #    print AdminApp.updateAccessIDs(appName, 0)
    #    AdminConfig.save()
    #print "*******************************************"
    if len(commandDict) < 1:
            #print "new dictionary"
            commandDict[appName] = command
    else:
        if  commandDict.has_key(appName):
          existingValue = commandDict[appName]
          #print "existing " + existingValue
          commandDict[appName] = existingValue + " " + command
        else:
          commandDict[appName] = command

print "Command List:"
print "*********************************************"

for v in commandDict.keys():
    printMyLine= "AdminApp.edit('" + v + "','[-MapRolesToUsers [" +  commandDict.get(v,
"Not found") + "]]')" 
    print printMyLine 

print "*********************************************"
print "*********************************************"

for v in commandDict.keys():
    printMyLine= "AdminApp.edit('" + v + "','[-MapRolesToUsers [" +  commandDict.get(v,
"Not found") + "]]')" 
    exec(printMyLine)    



#EXECUTING
# Save
print "*********************************************"
print "Saving ...."
AdminConfig.save()

print "*********************************************"

AdminNodeManagement.syncActiveNodes()
print '******* DONE *********'

