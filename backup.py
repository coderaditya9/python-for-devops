import shutil
import datetime
import os 

def backup_files(source, destination):
    today = datetime.date.today()
    backup_file_name = os.path.join(destination,f"backup_{today}_tar.gz")
    shutil.make_archive(backup_file_name.replace('tar.gz', ''),'gztar',source)

source = "/mnt/c/Users/aadid/OneDrive/Desktop/learn/devopslearn"
destination = "/mnt/c/Users/aadid/OneDrive/Desktop/learn/devopslearn/backups"

backup_files(source,destination)
    