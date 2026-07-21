import sys
import os
import time
import schedule

def DirectoryScanner(DirectoryPath = "Marvellous"):


    Border = "-"*40
    timestamp = time.ctime()


    LogFileName = "Marvel %s.log"%(timestamp)
    LogFileName = LogFileName.replace(" ","_")
    LogFileName = LogFileName.replace(":","_")
    print("LogFile Get Created With Name is :",LogFileName)
    

    fobj = open( LogFileName , "w")
    fobj.write(Border+"\n")
    fobj.write(" Marvellous Automation Script \n ")
    fobj.write(Border+"\n\n")

    fobj.write("Files From the Directory Are\n")
    fobj.write(Border+"\n\n")

    #loop  for printing only the file name we can also print folder and subFolder
    for FolderName,SubFolder,FileName in os.walk(DirectoryPath):
        for Fname in FileName:
            fobj.write(Fname+"\n")


    fobj.write(Border+"\n\n")  
    fobj.write("Log File Created at:",+timestamp)
    fobj.write("\n"+Border+"\n\n")    
    fobj.close()
        

    
def main():
    Border = "-"*40
    print(Border)
    print("  Marvellous Automation Script        ")
    print(Border)


    if(len(sys.argv) == 2):
        if((sys.argv[1]) == "--h" or (sys.argv[1] ) == "H"):
            print("This Automation Script is Used to trsvel the Directory ")
            print("For Better usage please check --u flag")

        elif((sys.argv[1] ) == "--u" or (sys.argv[1] ) == "--U"):
            print("Please Exceute the Script as ")
            print("Python Filname.py DirectoryName")
            print("Directory name should be Absulute Path ")

        else:
            #DirectoryScanner(sys.argv[1])

            schedule.every(30).seconds.do(DirectoryScanner , sys.argv[1])

            #loop which is infinite 
            while(True):    
                schedule.run_pending()  
                time.sleep(1)   #wake up at every 1 seconds and check the prending task 

            

    else:
        print("Invalid Number of Arguments")
        print("Plesse enter --h or --u for more Arguments")

    print(Border)
    print("  Thank you Marvellous Automation Script        ")
    print(Border)




if __name__ == "__main__":
    main()