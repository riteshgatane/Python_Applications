######################################################
#	
# 	Imported Libraries 
#
######################################################
import sys
import os
import time
import schedule
import shutil


#####################################################################################
#	FunctionNmae : ExtensionSeprate
#	Input :	       Through main
#	Decription:    It Check the Whole Folder and Seperate the Files according to the 
#                  Extension and Move the files to Automatically Made folder
#	Date :	       21/07/2026
#	Author :       Ritesh Changdeo Gatane
#
#####################################################################################

def ExtensionSeprate( DirectoryName ):

    #Made a Dictornary to cover all type of files and Given the FileName Accordingly 
    Target_Name = { ".py" : "Python_Files" , ".c" : "C_Files" , ".cpp" : "C++_Files" , 
    ".java" : "Java_Folders" , ".txt":"Text_Files" , ".pdf" : "PDF_Files" , ".docx":"Word_Files"}

    #For loop for travlling through the files and folders
    for FolderName,SubFolder,FileName in os.walk(DirectoryName):
        
        #travlling Through files
        for FileN in FileName :

            #Stores the File name And thier extensions in Name and Ext 
            Name , Ext = os.path.splitext(FileN)

            #If the Extensions are present then it will enter 
            if Ext in Target_Name:

                #Sender Files means path and their filename 
                source = os.path.join(FolderName , FileN)
                #Receiving Folder 
                destination = os.path.join(DirectoryName ,Target_Name[Ext])

                os.makedirs(destination , exist_ok = True)

                destinationfile = os.path.join(destination , FileN)   

                shutil.move(source , destinationfile)


    print("SuccesFully Moved the file ")


######################################################
#	FunctionNmae : main
#	Input :	       Through Command line arguments by 
#                  Giving Directory Name
#	Decription:    It control the script
#	Date :	       21/07/2026
#	Author :       Ritesh Changdeo Gatane
#
######################################################


def main():
    Border = "-"*40
    print(Border)
    print("          Automation Script ")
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
            DirectoryName = sys.argv[1]

            schedule.every(2).minutes.do(ExtensionSeprate , sys.argv[1])
            print(" Directory Name is :",DirectoryName)

            while(True):
                schedule.run_pending()
                time.sleep(1)

    else:
        print("Invalid Number of Arguments")
        print("Plesse enter --h or --u for more information")

    print(Border)
    print("  Thank you Automation Script        ")
    print(Border)


######################################################
#	
# 	Starter of the Automation Script 
#
######################################################	
if __name__ == "__main__":
    main()
