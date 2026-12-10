import schedule
import time
import django
import os
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'magazin_vestimentar.settings')
django.setup()

from aplicatie_vestimentara import tasks


def run_scheduler():
    schedule.every(2).seconds.do(tasks.punct_prezenta)
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("Scheduler oprit manual.")
        sys.exit()