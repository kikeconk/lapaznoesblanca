from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("mapas/", views.vista_mapas, name="mapas"),
    path("literatura/", views.literatura, name="literatura"),
    path("la-paz-no-es-blanca/", views.manifiesto, name="manifiesto"),
]
