import schedule
import time
import os


def scan():

    if os.path.exists("logs/error.log"):

        print("Error file found")

    else:

        print("No errors")


schedule.every(30).seconds.do(scan)

while True:

    schedule.run_pending()

    time.sleep(1)