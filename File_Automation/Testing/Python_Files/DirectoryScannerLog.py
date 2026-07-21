import sys
import os

def DirectoryScanner(DirectoryPath):
    print("Files From the Directory Are :")

    fobj = open("MarvellousLog.txt" , "w")
    fobj.write(" Marvellous Automation Script \n ")
    fobj.write("Files From the Directory Are\n")    


    #Written all the filenmae which are in Directory which is Marvellous 
    for FolderName,SubFolder,FileName in os.walk(DirectoryPath):
        for Fname in FileName:
            fobj.write(Fname+"\n")
            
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
            DirectoryScanner(sys.argv[1])
            

    else:
        print("Invalid Number of Arguments")
        print("Plesse enter --h or --u for more Arguments")

    print(Border)
    print("  Thank you Marvellous Automation Script        ")
    print(Border)




if __name__ == "__main__":
    main()