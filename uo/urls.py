from django.urls import path
from . import views

urlpatterns = [
    path("about/", views.about, name="about"),
    path("formation/<int:formation_id>", views.formation, name="formation"),
    path("ue/<int:ue_id>", views.ue, name="ue"),
    path("all_formation/", views.all_formation, name="all_formation"),
    path("all_ue/", views.all_ue, name="all_ue"),
    path("ue/ajouter", views.new_ue, name="new_ue"),
    path("", views.index, name="index"),
    path("ue/modifier/<int:ue_id>", views.edit_ue, name="edit_ue"),
    path("ue/supprimer/<int:ue_id>", views.delete_ue, name="delete_ue"),
    path(
        "formation/<int:formation_id>/details/",
        views.details,
        name="details",
    ),
]
