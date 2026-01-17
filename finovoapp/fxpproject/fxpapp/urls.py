from django.urls import path 
from . import views

urlpatterns = [
    path('', views.homepage, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.userdashboard, name='dashboard'),
    path('dashboard/addrec/', views.add_record, name='addrecord'),
    path('dev/',views.dev),
    #generaterecords
    path('dashboard/view/', views.view_records, name='view_records'), 
    path('logout/', views.fnlogout, name='logout'),
]









