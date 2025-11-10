from celery import shared_task
import time

@shared_task
def add_numbers(x, y):
    time.sleep(5)  # Simulate delay
    return x + y

@shared_task
def reverse_string(s):
    return s[::-1]  # Ensure this function exists!

@shared_task
def fetch_data():
    time.sleep(3)
    return {"status": "Success", "data": "Sample data"}
