from django.urls import path

from . import views


urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("profissional/agenda/", views.agenda_profissional, name="agenda_profissional"),
]
