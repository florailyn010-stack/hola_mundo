from django.urls import path
from . import views
urlpatterns = [
path('', views.saludo_principal, name='inicio'),
]