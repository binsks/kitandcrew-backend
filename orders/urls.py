from django.urls import path
from .import views

urlpatterns = [
    path('', views.create_order, name='create_order'),
    path('list/', views.order_list, name='order-list'),
    path('<int:pk>/', views.order_detail, name='order-detail'),
    path('admin-dashboard/', views.admin_dashboard, name='admin-dashboard'),
    path('admin-list/', views.admin_order_list, name='admin-order-list'),
    path('admin-update/<int:pk>/',views.admin_update_order_status,name='admin-update-order-status'),
    path('admin-detail/<int:pk>/',views.admin_order_detail,name='admin-order-detail'),  
]