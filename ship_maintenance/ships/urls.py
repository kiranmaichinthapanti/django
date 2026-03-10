from django.urls import path
from . import views

urlpatterns = [
    path('register-ship', views.create_ship, name='register_ship'),
    path('ship-list', views.ship_list,name='ship_list'),
    path('update-ship/<int:id>/', views.update_ship,name='update_ship'),
    path('delete-ship/<int:id>/', views.delete_ship,name='delete_ship'),
    path('create-maintenance/', views.create_maintenance, name ='create_maintenance'),
    path('all-maintenance/', views.all_maintenance, name = 'all_maintenance'),
    path('get-maintenance/<int:id>/', views.get_maintenance, name = 'get_maintenance'), 
    path('update-maintenance/<int:id>/', views.update_maintenance, name = 'update_maintenance'),
    path('delete-maintenance/<int:id>/', views.delete_maintenance, name = 'delete_maintenance'), 
]