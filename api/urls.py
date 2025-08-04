from home.views import index, api_get, api_create, api_update, api_delete
from django.urls import path

urlpatterns = [
    path('index/', index),
   # path("person/",person),
    path('person/get/', api_get),
    path('person/create/', api_create),
    path('person/update/', api_update),
    path('person/delete/', api_delete),
]