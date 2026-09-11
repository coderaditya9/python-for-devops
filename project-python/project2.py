import os
import time

folder = "/tmp"
days = 7

current_time = time.time()
total_size = 0
old_files = []

for root, dirs, files in os.walk(folder):

    for file in files:
        filepath = os.path.join(root, file)

        try:
            file_time = os.path.getmtime(filepath)

            age = (current_time - file_time) / (24 * 60 * 60)

            if age > days:
                size = os.path.getsize(filepath)

                old_files.append((filepath, size))
                total_size += size

        except PermissionError:
            continue

print("========== OLD FILES ==========")

if not old_files:
    print("No files older than 7 days found.")

else:
    for filepath, size in old_files:
        size_mb = size / (1024 * 1024)

        print(f"{filepath}  {size_mb:.2f} MB")

    total_mb = total_size / (1024 * 1024)

    print()
    print(f"Total space that can be freed: {total_mb:.2f} MB")

    answer = input("\nDo you want to delete these files? (yes/no): ")

    if answer.lower() == "yes":

        for filepath, size in old_files:
            try:
                os.remove(filepath)
                print(f"Deleted: {filepath}")

            except PermissionError:
                print(f"Permission denied: {filepath}")

        print("\nCleanup completed.")

    else:
        print("\nNo files were deleted.")