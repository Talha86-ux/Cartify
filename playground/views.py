from django.shortcuts import render
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from storefront.settings import FROM_EMAIL
from .tasks import notify_customers
import requests

@cache_page(5 * 60)
def say_hello(request):
    notify_customers('Setting celery')

    response = requests.get('https://httpbin.org/delay/2')
    data = response.json()
    return render(request, 'hello.html', {'name': data})
