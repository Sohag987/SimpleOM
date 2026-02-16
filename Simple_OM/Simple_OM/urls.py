"""
URL configuration for Simple_OM project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from core.views import *
from item.views import * 
from django.conf import settings 
from django.conf.urls.static import static 

urlpatterns = [
   
    path('admin/', admin.site.urls),
    path('cart/',view_cart,name='cart'),
    path('dashboard/',dashboard,name='dashboard'),
    path('login/',user_login,name='login'),
    path('logout/',user_logout,name='logout'),
    path('signup/',signup,name = 'signup'),
    path('items/<int:pk>',detail,name='detail'),
    path('',index,name='index'),
    path('contact/',contact,name='contact'),
    path('cart_item_remove/<int:cart_id>/',delete_from_cart,name="remove_from_cart"),
    path('browse/',browse_the_items,name = 'browse')
] + static(settings.MEDIA_URL , document_root = settings.MEDIA_ROOT)
