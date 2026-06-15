from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("register", views.register),
    path("login", views.login),
    path("logout", views.logout),
    path("dashboard", views.dashboard),
    path("dashboard/create_game", views.create_game),
    path("dashboard/game", views.show_game),
    path("game/<int:id>", views.details_game),
    path("game/edit", views.edit_game),
    path("game/add_to_favorite", views.add_to_favorit),
    path("game/delete", views.delete_game),
    path("profile/<int:id>", views.profile),
]
