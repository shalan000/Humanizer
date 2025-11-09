from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('api/humanize/', views.humanize_api, name='humanize_api'),
]



