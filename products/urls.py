from django.urls import path
from .import views
urlpatterns = [
    path('',views.product_list,name='product-list'),
    path('<int:pk>/',views.product_detail,name='product-detail'),  
    path('stock/', views.stock_management, name='stock-management'),
    path('stock/<int:pk>/', views.stock_management, name='update-stock'),
]