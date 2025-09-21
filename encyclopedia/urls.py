from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:title>", views.entry, name='entry'),
    path("new", views.new_page, name="new"),
    path("wiki/edit/<str:title>", views.editing, name="edit"),
    path("random/page/",views.rand, name="random"),
    path("search/", views.search, name="search")
]
