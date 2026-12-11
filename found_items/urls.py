from django.urls import path
from . import views
app_name = 'found_items'
urlpatterns = [path('', views.item_list, name='list'), path('add/', views.item_create, name='add'), path('<int:pk>/', views.item_detail, name='detail'), path('<int:pk>/edit/', views.item_update, name='edit'), path('<int:pk>/delete/', views.item_delete, name='delete')]
