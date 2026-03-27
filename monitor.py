import psutil
import time
import os

SCALE_OUT = 75
SCALE_IN = 30

vm_created = False

print("Monitoring is started")

while True:
    cpu = psutil.cpu_percent(interval=2)
    print(f"CPU Usage: {cpu}%")

    if cpu > SCALE_OUT and not vm_created:
        print("CPU is high, CREATING VM IN GCP...")
        os.system("bash trigger_cloud.sh")
        vm_created = True

    elif cpu < SCALE_IN and vm_created:
        print("CPU is low, DELETING VM IN GCP")
        os.system("bash delete_cloud.sh")
        vm_created = False

    time.sleep(10)