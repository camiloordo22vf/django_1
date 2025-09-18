from django.urls import path
from . import views

urlpatterns = [
    path("nuevo/", views.coffee_create, name="coffee_new"),
    path("success/", views.coffee_success, name="coffee_success"),
]
