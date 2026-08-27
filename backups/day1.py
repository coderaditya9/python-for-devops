# def add(a, b):
#     return a + b

# result = add(10, 30)
# print(result)


        #CHECK EVEN OR ODD

# def even_odd(num):
#     if num % 2 == 0:
#         print(num, "is even")
#     else:
#         print(num, "is odd")


# even_odd(14)
# even_odd(13)


                  # find the largest nmumber amoung a , b , c


# def largest_number(a, b ,c):
#     if ( a > b) and (a > c):
#         print(a, "largest number")
#     elif (b > a) and (b > c):
#         print(b, "largest number")
#     else:
#         print(c, "largest number")

# largest_number(12, 13, 15)


                #find positive negative or zero
# def check_number(num):
#     if num > 0:
#         return "positive"
#     elif num < 0:
#         return "negative"
#     else:
#         return "zero"


# print(check_number(10))
# print(check_number(-5))
# print(check_number(0))

                  


#                   #check disk usage
# import os
# def check_disk():
#     print(os.system("df -h"))

# check_disk()

                   #check whter the file exist

# import os 

# file = input("enter the file name : ")

# def check_file():
#     if os.path.exists(file):
#         print("file exist")
#     else:
#         print("path not exist")

# check_file()


                        #check the directory is exist 
# import os 

# dir = input("enter the directory name : ")

# def check_dir():
#     if os.path.isdir(dir):
#         print("the directory not exist")
#     else:
#         print("the directory not exist")

# check_dir()


                          #find largst file  

# import os 

# def find_largest_file(folder):
#     largest_file = None
#     largest_size = 0

#     for file in os.listdir(folder):
#         path = os.path.join(folder, file)

#         if os.path.isfile(path):
#             size = os.path.getsize(path)

#             if size > largest_size:
#                 largest_size = size
#                 largest_file = path

#     return largest_file, largest_size


# file,size = find_largest_file(".")

# print("largest file :", file)
# print("largest size:",size, "bytes")


                                    #get file size and print waring

# import os

# def file_size(path):
#     if os.path.isfile(path):
#         size = os.path.getsize(path)
#         size_mb = size / (1024 * 1024)

#         print("file size:", size_mb, "mb")

#         if size_mb > 100:
#             print("warning : file size is too high")
#     else:
#             print("file does nt exist")


# file_size("backup.py")


                        #check the disk usage 

# import shutil

# def check_disk():

#     total, used, free = shutil.disk_usage("/")

#     usage_percent = (used / total) * 100

#     if usage_percent > 80:
#         print("Disk usage is high")
#     else:
#         print("Disk usage is normal")

#     print("Disk usage:", round(usage_percent, 2), "%")

# check_disk()

                            #check available memory 

# import psutil
# def check_mem():
#     memory = psutil.virtual_memory()

#     print("total memory : ",memory.total)
#     print("used memory: ", memory.used)
#     print("available memory :",memory.available)

# check_mem()

                        #find old files 

# import os
# import time

# def find_old_files(directory, days):
#     if not os.path.exists(directory):
#         print("Directory does not exist")
#         return

#     current_time = time.time()
#     old_time = current_time - (days * 24 * 60 * 60)

#     for file in os.listdir(directory):
#         path = os.path.join(directory, file)

#         if os.path.isfile(path):
#             modified_time = os.path.getmtime(path)

#             if modified_time < old_time:
#                 print("Old file:", path)

# find_old_files(".", 7)

                                    #find the error message n log file 

# import os

# logfile = input("enter the log file name: ")

# def check_file():
#     count = 0

#     if os.path.isfile(logfile):
#         with open(logfile, "r") as file:
#             for line in file:
#                 if "ERROR" in line:
#                     count += 1
                
#         print("total ERROR message: ", count)

#     else:
#         print("no log file found")

# check_file()

    
                            #get last 20 line 

# import os 

# logfile = input("enter the log file name : " )

# def check_file():
#     error = []

#     if os.path.exists(logfile):
#         with open(logfile, "r") as file:
#             for line in file:
#                 if "ERROR" in line:
#                     error.append(line)
#                     print(error[-20:])
#     else:
#         print("no log file found")

# check_file()

                        #find error for a specified date 

# import os

# logfile = input("Enter the log file name: ")
# date = input("Enter the date to search: ")

# def check_file_date(logfile, date):
#     count = 0

#     if os.path.exists(logfile):
#         with open(logfile, "r") as file:
#             for line in file:
#                 if date in line and "ERROR" in line:
#                     count += 1
#                     print(line.strip())

#         print("Total count:", count)

#     else:
#         print("Log file not found")

# check_file_date(logfile, date)

                                #find error for a service
# import os

# def check_service(logfile, service):
#     if os.path.exists(logfile):
#         with open (logfile, "r") as file:
#             found = False
#             for line in file:
#                 if service in line and "ERROR" in line:
#                     print(line.strip())
#                     found = True
#             if not found:
#                 print("no error found for this service")

#     else:
#         print("no log file found")

# logfile = input("enter the log file name :")
# service = input("enter the service name : ")

# check_service(logfile, service)


                            #find most common eror


# from collections import Counter
# import os


# def find_most_common_error(logfile):

#     if not os.path.exists(logfile):
#         print("Log file not found")
#         return

#     errors = []

#     with open(logfile, "r") as file:
#         for line in file:
#             if "ERROR" in line:
#                 error = line.split("ERROR", 1)[1].strip()
#                 errors.append(error)

#     if errors:
#         most_common = Counter(errors).most_common(1)

#         print("Most common error:", most_common[0][0])
#         print("Count:", most_common[0][1])
#     else:
#         print("No errors found")


# logfile = input("Enter log file name: ")

# find_most_common_error(logfile)


                                  # find ip address causing error
   
# from collections import Counter
# import re                               
# import os

# logfile = input("enter the logfile name: ")

# def check_ip(logfile):
#     count = 0
#     ip = []

#     if os.path.exists(logfile):
#         with open (logfile, "r") as file:
#             for line in file:
#                 if "ERROR" in line:

#                     ip = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', line)

#                     if ip:
#                         ip.append(ip[0])
        
#         if ip:
#             most_common = Counter(ip).most_common(1)

#             print("most common ip : ", most_common[0][0])
#             print("count error : ", most_common[0][1])

#         else:
#             print("no error ips found")

# check_ip(logfile)


                    #find error warning info in one logfile 

# import os 

# logfile = input("enter the logfile name : ")

# def check_all(logfile):
#     error_count = 0
#     warning_count = 0
#     info_count = 0
#     total_line = 0


#     if os.path.exists(logfile):
#         with open(logfile, "r") as file:
#             for line in file:
#                 total_line += 1

#                 if "ERROR" in line:
#                     error_count += 1
#                 elif "WARNING" in line:
#                     warning_count += 1
#                 elif "INFO" in line:
#                     info_count+= 1

#     else:
#         print("no log file found")
                
        

#     print("total error lines  :", error_count)
#     print("total warning line :", warning_count)
#     print("total info lines : ", info_count)
#     print("total lines: ", total_line)

# check_all(logfile)


                        #check service status 
# import subprocess

# def check_service(service):

#     result = subprocess.run(
#         ["systemctl", "is-active", service],
#         capture_output=True,
#         text=True
#     )

#     status = result.stdout.strip()

#     if status == "active":
#         print(service, "is running")

#     elif status == "inactive":
#         print(service, "is stopped")

#     else:
#         print(service, "is not found or failed")


# service = input("Enter service name: ")

# check_service(service)

                            #restart the failed commands 

# import subprocess

# service = input("enter the service name : ")
# def restart_service(service):
#     result = subprocess.run(
#         ["systemctl", "is-active", service],
#         capture_output=True,
#         text=True
#     )
#     status = result.stdout.strip()

#     if status == "active":
#         print(service, "is running")
#     elif status == "inactive":
#         print(service, "is not running")
#         print(service, "is restarting...")
#         subprocess.run(
#             ["sudo", "systemctl", "restart", service]
#         )
#         print(service)
#     else:
#         print("failed to restart")

# restart_service(service)

                            #check multiple service


# import subprocess

# def check_services(services):

#     for service in services:

#         result = subprocess.run(
#             ["systemctl", "is-active", service],
#             capture_output=True,
#             text=True
#         )

#         status = result.stdout.strip()

#         if status == "active":
#             print(service, "is running")
#         else:
#             print(service, "is not running")


# services = ["ssh", "docker", "nginx"]

# check_services(services)

                            #Automatically restart stopped service

# import subprocess
# import time

# service = input("enter the service name : ")

# def check_service(service):
#     result = subprocess.run(
#         ["systemctl", "is-active", service],
#         capture_output=True,
#         text=True
#     )

#     status = result.stdout.strip()

#     if status == "active":
#         print(service, "running")
#     else:
#         print(service, "stopped")
#         time.sleep(5)
#         print("restarting the service....")
#         subprocess.run(
#             ["sudo", "systemctl", "restart", service],
#             capture_output=True,
#             text=True
#         )
#         time.sleep(3)
#         print(service, "is restart successfully")

#         subprocess.run(
#         ["systemctl", "is-active", service],
#             capture_output=True,
#             text=True
#             )

#         print(service, "running")

# check_service(service)  

                                #check servcice and create alert 

# import subprocess
# import time
# from datetime import datetime

# service = input("enter the service name : ")

# def check_service(service):
#     result = subprocess.run(
#         ["systemctl", "status", service],
#         capture_output=True,
#         text=True
#     )
#     status = result.stdout.strip()

#     if status == "active":
#         print("service is running")
#         time.sleep(3)
#         print("ALERT : no problem ", service, "is running")
#     else:
#         print(service, "is not running")
#         time.sleep(3)
#         print("ALERT :", service, "is down")
#         with open ("test.log", "a") as file:
#             file.write(f"{datetime.now()} ALERT : {service}service is down\n")

# check_service(service)


                           #Check website availability

# import requests

# site = input("enter the site name  : ")
# response = requests.get(site)

# def check_site(site):
#     if response.status_code == 200:
#         print("website is up")
#     else:
#         print("website is down")

# check_site(site)
    
                                #Check HTTP status code

# import requests

# site = input("enter the service name : ")
# response = requests.get(site)

# def check_code(site):
#      try:
#         status = response.status_code
#         print("HTTP status code : ", status)

#         if 200 <= status < 300:
#                 print("website is up : sucess")

#         elif 300 <= status < 400:
#                 print("website redirected")

#         elif 400 <= status < 500:
#                 print("client server")

#         elif 500 <= status < 600:
#                 print("server error")

#      except requests.exceptions.RequestException:
#             print("website is don or unreacheable")

# check_code(site)


                                #Check response time

# import requests
# import time

# site = input("enter the website name : ")
# start = time.time()
# response = requests.get(site)

# def check_timE(site):
#     if response.status_code == 200:
#         print("website is up")
#     else:
#         print("website is down")

# end = time.time()
# response_time = end - start
# print("response time:", round(response_time, 2),"seconds")

# check_timE(site)


                                #Retry website connection
# import requests
# import time

# def check_website(url):
#     max_retries = 3

#     for attempt in range(1, max_retries + 1):
#         try:
#             response = requests.get(url, timeout=5)

#             if response.status_code == 200:
#                 print("Website is UP")
#                 return

#             else:
#                 print("Website returned status:", response.status_code)

#         except requests.exceptions.RequestException:
#             print(f"Attempt {attempt} failed")

#         if attempt < max_retries:
#             print("Retrying...")
#             time.sleep(2)

#     print("ALERT: Website is DOWN")


# url = input("Enter website URL: ")

# check_website(url)



                                #Monitor multiple websites

import requests

site = [
    "https://google.com",
    "https://github.com",
    "https://python.org",
    "https://example.invalid"
]

def check_site(site):
    for url in site:
        try:
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                print(url, " : UP")
            else:
                print(url, "-> ERROR", response.status_code)

        except requests.exceptions.RequestException:
            print(url, " : DOWN")


check_site(site)