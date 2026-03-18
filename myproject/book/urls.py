from django.urls import path
from . import views


urlpatterns = [path('', views.home, name="home"),
               path('addrecord/', views.addrecordpage, name="addrecordpage"),
               path('addrecord/addingrecord', views.addrecorddb, name="addrecorddb"),
               path('displayrecord/', views.displayrecorddb, name="displayrecorddb"),
               path('deleterecord/', views.deleterecordpage, name="deleterecordpage"),
               path('deleterecord/deletingrecord', views.deleterecorddb, name="deleterecorddb"),
               path('updaterecord/', views.updaterecordpage, name="updaterecordpage"),
               path('updaterecord/updating', views.updaterecorddb, name="updaterecorddb"),
               path('searchrecord/', views.searchrecordpage, name="searchrecordpage"),
               path('searchrecord/searchrecorddb', views.searchrecorddb, name="searchrecorddb"),]