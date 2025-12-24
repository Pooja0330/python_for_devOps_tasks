# # Day 01 – Introduction to Python for DevOps

# ## Task

# Today’s goal is to write your **first Python script**.

# You will create a Python script that:
# - Takes threshold values (CPU, disk, memory) from **user input**
# - Also fetches system metrics using a Python library (example: `psutil`)
# - Compares metrics against thresholds
# - Prints the result to the **terminal**

# This is your first step towards thinking like a DevOps engineer using Python.

import psutil

def check_threshold_values():
    cpu_threshold= int(input("enter cpu threshold value: "))
    disk_threshold=int(input("enter disk threshold value: "))
    memory_threshold=int(input("enter memory threshold value: "))

    cpu_usage=psutil.cpu_percent(interval=1)
    print("cpu threshold value is %: ",cpu_usage)

    disk_usage=psutil.disk_usage('/').percent
    print("disk threshold value is %: ",disk_usage)

    memory_usage = psutil.virtual_memory().percent
    print("memory threshold value is %: ",memory_usage)

# - Compares metrics against thresholds

    if cpu_usage >cpu_threshold:
     print("threshold value exceeded!!")
    elif disk_usage>disk_threshold:
     print("disk threshold value exceeded")
    else:
     print("memory threshold value exceeded!")




check_threshold_values()