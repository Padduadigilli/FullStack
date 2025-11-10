# myapp/views.py

from django.http import JsonResponse
from .tasks import add_numbers, reverse_string, fetch_data

def run_tasks(request):
    result1 = add_numbers.delay(5, 10)  # Async Task
    result2 = reverse_string.delay("Celery Task")
    result3 = fetch_data.delay()

    return JsonResponse({
        "add_numbers_task_id": result1.id,
        "reverse_string_task_id": result2.id,
        "fetch_data_task_id": result3.id
    })


