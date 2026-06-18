import schedule
import subprocess
import os
import time


def scan():

    if os.path.exists("logs/error.log"):

        print("Error Found")
        print("Running AI Fixer...")

        subprocess.run(["python", "fixer.py"])

    else:

        print("No errors")


schedule.every(30).seconds.do(scan)


while True:

    schedule.run_pending()

    time.sleep(1)