from django.urls import path
from . import views
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("inicio/<int:pk>", views.detalle, name="detalle"),
    path("categorias/", views.categorias, name="categorias"),
    path("catalogo/", views.catalogo, name="catalogo"),
    path("zona-privada/", views.zona_privada, name="zona_privada"),
    path("crear-plan/", views.crear_plan, name="crear_plan"),
    path("registro/", views.registro, name="registro"),
]