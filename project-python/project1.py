import socket
import platform
import psutil
import subprocess
import requests

print("---- DEVOPS SYSTEM HEALTH ----")
print()
print(".... System information ....")
print()
print("Hostname : ", socket.gethostname())
print("OS : ", platform.platform())
print("Uptime : ", psutil.boot_time())
print()
print(".... Resource Monitoring ....")
print()

#cpu usage 
usage = psutil.cpu_percent()
print("Cpu usage : ", usage)

if usage > 80:
    print("Warning : cpu usage is high")
else:
    print("cpu usage is normal")


#ram usage 
usage1 = psutil.virtual_memory().percent
print("Ram usage : ", usage1)

if usage1 > 80:
    print("Warning : ram usage is high")
else:
    print("ram usage is normal")


#disk usage 
usage2 = psutil.disk_usage("/").percent
print("Disk usage : ", usage2)

if usage > 80:
    print("Warning : disk usage is high ")
else:
    print("disk usage is normal")


#service checker
print()
print(".... Devops service checker ....")
print()

services = ["ssh", "docker", "nginx"]

for service in services:


    result = subprocess.run(
        ["systemctl", "is-active", service],
        capture_output=True,
        text=True
    )

    status = result.stdout.split()

    if status == 200:
        print(service, ": running")
    else:
        print(service, " : stopped")


#website checker
print()
print(".... Website Monitoring ....")
print()

website = ["https://google.com", "https://github.com", "https://amazon.in"]

for site in website:
    response = requests.get(site, timeout=5)
    try:
        if response.status_code == 200:
            print(site, " : UP")
        else:
            print(site, " : DOWN")
    except requests.RequestException:
        print("website is down due to some error...") 



