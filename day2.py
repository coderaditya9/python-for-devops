# import os
# import shutil
# from datetime import datetime

# source = input("enter the source directory name : ")

# if os.path.exists(source):

#     backup_folder = "backup"
#     os.makedirs(backup_folder, exist_ok=True)

#     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#     filename = os.path.basename(source)

#     backup_file = f"{backup_folder}/{filename}_{timestamp}"

#     shutil.copy(source, backup_file)

#     print("backup created successfully")
#     print("backup location :", backup_file)

# else:
#     print("file does not exist")



