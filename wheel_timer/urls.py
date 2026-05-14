from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', auth_views.LoginView.as_view(), name='login'),
    path('home/', views.home, name='home'),

    # your sales views
    path('products/', views.product_list, name='product_list'),
]