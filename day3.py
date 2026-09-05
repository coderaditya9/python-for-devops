# # # import subprocess

# # # service = input("enter the service name : ")
# # # result = subprocess.run(
# # #     ["systemctl", "is-active", service],
# # #     capture_output=True,
# # #     text=True
# # # )

# # # status = result.stdout.split()

# # # if status == "active":
# # #     print(service, ": running")
# # # elif status == "inactive":
# # #     print(service, ": stopped")
# # # else:
# # #     print("service not installed")



# # import os

# # file = input("enter the log file name : ")
# # count = 0

# # if os.path.exists(file):
# #     with open(file, "r") as file:
# #         for line in file:
# #             if "ERROR" in line:
# #                 count += 1
# #             if count > 10:
# #                 print("critical : too many errors")
# #             elif count < 10:
# #                 print("error found")
# #             else:
# #                 print("no errors")
# # else:
# #     print("no log file found")



# import psutil

# ram = psutil.virtual_memory()
# disk = ram.available

# if disk < 20 * 1024 * 1024:
#     print("too low memory ...")
# else:
#     print("memory is oKK")



# import os 

# source = input("enter the source directory name : ")
# backup = input("enter the backup directory name : ")

# if os.path.exists(source):
#     if os.path.exists(backup):
#         print("the backup directory exist ")
#     else:
#         os.mkdir(backup)
#         print("the directory successfully created")

# else:
#     print("the source directory cannot exist")


# import os

# directory = input("enter the directory name : ")
# count = 0

# if os.path.isdir(directory):
#     for file in os.listdir(directory):
#         if file.endswith(".log"):
#             count += 1
#             print(file)
#             print("total log file : ", count)
# else:
#     print("no log file found")
            
    

import psutil

# usage0 = psutil.cpu_percent()
# usage1 = psutil.virtual_memory().percent
# usage2 = psutil.virtual_memory().available
# usage3 = psutil.disk_usage("/").percent


# if usage0 > 80:
#     print("CPU usage is high")
# else:
#     print("CPU usage is normal")


# if usage1 > 80:
#     print("RAM usage is high")
# else:
#     print("RAM usage is normal")


# if usage2 < 20 * 1024 * 1024 * 1024:
#     print("Available RAM is low")
# else:
#     print("Available RAM is normal")


# if usage3 > 80:
#     print("Disk usage is high")
# else:
#     print("Disk usage is normal")




from collections import Counter
import os

logfile = input("Enter the log file name: ")

if os.path.exists(logfile):

    ip_address = []

    with open(logfile, "r") as file:
        for line in file:

            if line.strip():
                ip = line.split()[0]
                ip_address.append(ip)

    most_common = Counter(ip_address).most_common(1)

    print("Most common IP:", most_common[0][0])
    print("Count:", most_common[0][1])

else:
    print("Log file does not exist")