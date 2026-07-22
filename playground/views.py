from django.shortcuts import render
from storefront.settings import FROM_EMAIL
from .tasks import notify_customers


def say_hello(request):
    notify_customers('Setting celery')
    return render(request, 'hello.html', {'name': 'Mosh'})
