from django.urls import path
from . import views
urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("plan/<int:pk>", views.detalle, name="detalle"),
    path("plan/<int:pk>/favorito/", views.alternar_favorito, name="alternar_favorito"),
    path("categorias/", views.categorias, name="categorias"),
    path("catalogo/", views.catalogo, name="catalogo"),
    path("zona-privada/", views.zona_privada, name="zona_privada"),
    path("crear-plan/", views.crear_plan, name="crear_plan"),
    path("registro/", views.registro, name="registro"),
    path("login/", views.login, name="login"),
    path("cerrar-sesion/", views.cerrar_sesion, name="cerrar_sesion"),
    path("planes/<int:pk>/get/", views.obtener_plan, name="obtener_plan"),
    path("planes/<int:pk>/put/", views.cambiar_datos_plan, name="cambiar_datos_plan"),
    path("planes/<int:pk>/patch/", views.actualizar_plan, name="actualizar_plan"),
    path("planes/<int:pk>/delete/", views.eliminar_plan, name="eliminar_plan"),
]