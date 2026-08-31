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



# import requests

# servers = [
#     "google.com",
#     "github.com",
#     "python.org",
#     "ubuntu.com",
#     "example.com"
# ]

# def check_server_run():
#     for site in servers:
#         try:
#             response = requests.get("https://" + site, timeout=5)

#             if response.status_code == 200:
#                 print(site, ": UP")
#             else:
#                 print(site, ": DOWN")

#         except:
#             print(site, ": DOWN")

# check_server_run()

# import os
# file = input("enter the file name : ")

# def check_extension():
#     if os.path.exists(file):
#         name, extension = os.path.splitext(file)
#         print(name)
#         print(extension)

# check_extension()



# import os
# from datetime import date

# file = input("enter the log file name : ")

# error_count = 0
# Warning_count = 0
# info_count = 0

# if os.path.exists(file):
#     with open(file,"r") as file:
#         for line in file:
#             if "ERROR" in line:
#                 error_count += 1
#             elif "WARNING" in line:
#                 Warning_count += 1
#             else:
#                 info_count += 1

#         date = date.today()

# print("---- daily log file report ----")
# print()
# print("DATE : ", date)
# print("ERROR : ", error_count)
# print("WARNING : ",Warning_count)
# print("INFO : ", info_count)


# import os

# directory = input("enter the directory name : ")

# if os.path.isdir(directory):
#     for file in os.listdir(directory):
#         path = os.path.join(directory,file)
#         if os.path.isfile(path):
#             if os.path.getsize(path) > 50 * 1024 * 1024:
#                 print(file)

# else:
#     print("no file found from this name")


# import psutil

# def check_cpu():
#     check = psutil.cpu_percent(interval=1)
#     print(check)

# check_cpu()


# import psutil

# def check_ram():
#     ram = psutil.virtual_memory().percent
#     print(ram)

# check_ram()



# import subprocess

# services = ["nginx", "docker", "ssh"]

# def check_service(services):
#     for service in services:
#         result = subprocess.run(
#             ["systemctl", "is-active", service],
#             capture_output=True,
#             text=True 
#         )

#         status = result.stdout.strip()

#         if status == "active":
#             print(service,": running")
#         else:
#             print(service,": not running")

# check_service(services)


# import os
# import time

# directory = input("Enter directory path: ")

# old_files = set(os.listdir(directory))

# while True:
#     new_files = set(os.listdir(directory))

#     created = new_files - old_files

#     for file in created:
#         print("New file created:", file)

#     old_files = new_files
#     time.sleep(2)




# import requests

# websites = [
#     "https://google.com",
#     "https://github.com",
#     "https://youtube.com"
# ]

# for website in websites:
#     try:
#         response = requests.get(website, timeout=5)
#         print(website, "is UP")
#     except:
#         print(website, "is DOWN")


import requests

websites = [
    "https://google.com",
    "https://github.com",
    "https://youtube.com"
]

def check_website():
    for site in websites:
        try:
            response = requests.get(site, timeout=5)
            time = response.elapsed.total_seconds()
            print(site, ": UP"
                  , time)
        except:
            print(site, " : DOWN")

check_website()

    