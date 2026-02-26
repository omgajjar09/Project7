import datetime
import os

def create_file(filename):
    filename=filename
    try:
        with open(filename,"x") as file:
            print("\nFile Created Successfully!")
            print("="*25)
    except:
        print("\nError : File Not Found\n")

def write_file(filename,entry):
    filename=filename
    entry=entry
    try:
        if os.path.exists(filename):
            with open(filename,"w") as file:
                file.write(f"{entry}\n")
            print("\nDate written Successfully!")
            print("="*25)
        else:
            print("\nFile not existed!\n")
    except PermissionError:
            print("\nError : permissionError denied while writing to file.\n")

def read_file(filename):
    filename=filename
    try:
        if os.path.exists(filename):
            with open(filename,"r") as file:
                data=file.read()
                if data.strip():
                    print("\nFile Content:")
                    print(data.strip(),"\n")
                    print("="*25)
                else:
                    print("\n")
                    print("="*25)
        else:
            print("\nFile not existed!\n")
            print("="*25)
    except FileNotFoundError:
        print("\nError : File not found!.\n")
        
def app_file(filename,add):
    filename=filename
    add=add
    try:
        if os.path.exists(filename):
            with open(filename, "a") as file:
                file.write(add)
            print("\nData Append Successfully!")
            print("="*25)
        else:
            print("\nFile not existed!\n")
            print("="*25)
    except FileNotFoundError:
        print("\nError: File not found!\n")
        print("="*25)

def __del__():
    pass