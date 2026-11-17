from django.urls import path
from . import views
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("inicio/<int:pk>", views.detalle, name="detalle"),
]