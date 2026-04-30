from django.contrib import admin
from django.urls import path
from board import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.log_list, name='log_list'),
    path('create/', views.log_create, name='log_create'),
    path('update/<int:pk>/', views.log_update, name='log_update'), # 추가
    path('delete/<int:pk>/', views.log_delete, name='log_delete'), # 추가
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
