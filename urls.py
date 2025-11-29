from django.http import JsonResponse
from django.conf.urls import url

def hello_world(request):
    return JsonResponse({'message': 'Hello World'})

urlpatterns = [
    url(r'^api/hello/$', hello_world),
]