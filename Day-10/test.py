import os

folders_list=input("Please provide list of folders names with spaces in between: ").split()

for folder in folders_list:
    try :
        file = os.listdir(folder)
    except FileNotFoundError:
        print("Please provide a valid folder name, looks like folder does not exist: " + folder)
        break
    except PermissionError:
        print("No access to the folder: " + folder)
        break
    
    print("====== listing files for the folder ============= : " + folder)
    
    for files in file:
        print(files)


