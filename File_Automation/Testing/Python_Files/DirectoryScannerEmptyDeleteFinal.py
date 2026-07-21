
################################################################################
#    Importing Libraries
################################################################################

import sys
import os
import time
import schedule

################################################################################
#   Function name : DirectoryScanner
#   Output        : Name of Directory
#    Description   : Delete all files periodically
#    Date          : 19 July 2026
#   Author        : Ritesh Changdeo Gatane
#
################################################################################

def DirectoryScanner(DirectoryPath):

    Border = "-"*40
    timestamp = time.ctime()

    LogFileName = "Marvellous %s.log"%(timestamp)
    LogFileName = LogFileName.replace(" ","_")
    LogFileName = LogFileName.replace(":","_")

    Ret = False
    Ret = os.path.exists(DirectoryPath)

    if(Ret == False):
        print("Marvellous Automation Error : Thier is No Such Directory with Name ",DirectoryPath)
        return 

    Ret = os.path.isdir(DirectoryPath)
    if(Ret == False):
        print("Marvellous Automation Error : It is Not a Directory with name ",DirectoryPath)
        return
    


    print("LogFile Get Created With Name is :",LogFileName)
    

    fobj = open( LogFileName , "w")
    fobj.write(Border+"\n")
    fobj.write(" Marvellous Automation Script \n ")
    fobj.write(Border+"\n\n")

    fobj.write("Files From the Directory Are\n")
    fobj.write(Border+"\n\n")

    TotalFiles = 0 
    EmptyFile = 0

    for FolderName,SubFolder,FileName in os.walk(DirectoryPath):
        for Fname in FileName:
            TotalFiles = TotalFiles + 1

            Fname = os.path.join(FolderName , Fname)
            fobj.write(f"{Fname} :{os.path.getsize(Fname)}bytes\n")

            if(os.path.getsize(Fname) == 0 ):
                EmptyFile = EmptyFile + 1
                os.remove(Fname)



    fobj.write(Border+"\n\n")

    fobj.write(f"Total Files Scanned : {TotalFiles}\n")
    fobj.write(f"Total EmptyFile : {EmptyFile}\n")


    fobj.write(Border+"\n\n")

    fobj.write("Log File Created at:"+timestamp)
    fobj.write("\n"+Border+"\n\n")    
    fobj.close()

################################################################################
#   Function name : DirectoryScanner
#   Output        : Name of Directory
#   Description   : It Controls the Script
#   Date          : 19 July 2026
#   Author        : Ritesh Changdeo Gatane
################################################################################
        

    
def main():
    Border = "-"*40
    print(Border)
    print("  Marvellous Automation Script    ")
    print(Border)


    if(len(sys.argv) == 2):
        if((sys.argv[1]) == "--h" or (sys.argv[1] ) == "--H"):
            print("This Automation Script is Used to trsvel the Directory ")
            print("For Better usage please check --u flag")

        elif((sys.argv[1] ) == "--u" or (sys.argv[1] ) == "--U"):
            print("Please Exceute the Script as ")
            print("Python Filname.py DirectoryName")
            print("Directory name should be Absulute Path ")

        else:
            #DirectoryScanner(sys.argv[1])

            schedule.every(1).minutes.do(DirectoryScanner , sys.argv[1])

            while(True):
               schedule.run_pending()
               time.sleep(1)

                

    else:
        print("Invalid Number of Arguments")
        print("Plesse enter --h or --u for more Arguments")

    print(Border)
    print("  Thank you Marvellous Automation Script        ")
    print(Border)



################################################################################
#   Starter of the Automation Script
################################################################################

if __name__ == "__main__":
    main()