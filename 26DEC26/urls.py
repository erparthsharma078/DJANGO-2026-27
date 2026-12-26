"""
URL configuration for MyFirstProject project

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from myapp import views
from myapp2 import views1


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('hello', views.hello, name='hello'),
    path('app2', views1.home1, name='home1'),
    path('about',views.about,name='about'),
    path('product',views.product,name='product'),
    path('contact',views.contact,name='contact'),
    # path('ownpage',views.ownpage,name='ownpage'),
    path('navbar',views.navbar1,name='navbar'),
    # path('page2',views.page2,name='page2')
    
    
    path('insertdata',views.insert_data,name='insert_data'),
    
    path('getdata',views.get_data,name='get_data'),
    
    path('updatedata/<int:id>',views.update_data,name='update_data'),
    ]