from django.contrib import admin
from django.urls import path
from api.views import hello, home

urlpatterns = [
    path('', home),                 # ← Головна сторінка
    path('admin/', admin.site.urls),
    path('api/hello/', hello),
]
