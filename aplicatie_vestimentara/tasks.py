import schedule
import time
import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'magazin_vestimentar.settings')
django.setup()

def punct_prezenta():
    print("Punct de prezenta")