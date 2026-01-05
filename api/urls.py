from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# REST API Router
router = DefaultRouter()
router.register(r'items', views.ItemViewSet, basename='item')

urlpatterns = [
    # REST API endpoints
    path('v1/', include(router.urls)),
    
    # Frontend views
    path('', views.item_list, name='item-list'),
    path('create/', views.item_create, name='item-create'),
    path('update/<int:id>/', views.item_update, name='item-update'),
    path('delete/<int:id>/', views.item_delete, name='item-delete'),
]
