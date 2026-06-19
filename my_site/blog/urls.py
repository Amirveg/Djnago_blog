from django.urls import path
from . import views


urlpatterns = [
    path('',views.home, name='home'),
    path('check/<slug:slug_post>', views.check, name = 'check'),
    path('add', views.addpost, name='add'),
    path('about_page', views.about, name='about'),

]