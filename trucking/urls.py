from django.urls import path
from . import views

urlpatterns = [
    path('trucks/', views.truck_list, name='truck_list'),
    path('trucks/add/', views.truck_add, name='truck_add'),
    path('trucks/edit/<int:pk>/', views.truck_edit, name='truck_edit'),
    path('trucks/delete/<int:pk>/', views.truck_delete, name='truck_delete'),
]
