from django.contrib import admin
from django.urls import path, include
from trucking import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('trucks/', include('trucking.urls')),
]
