from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('gallery/', views.gallery, name='gallery'),
    path('reviews/', views.reviews, name='reviews'),
    path('login/', views.login_user, name='login_user'),
    path('register/', views.register_user, name='register_user'),
    path('contact/', views.contact, name='contact'),
    path('view_contact/', views.view_contact, name='view_contact'),
    path('update_contact/<int:pk>/', views.update_contact, name='update_contact'),
    path('delete_contact/<int:pk>/', views.delete_contact, name='delete_contact'),
    path('book/', views.book, name='book'),
    path('appointment/', views.appointment, name='appointment'),
    path('view_appointment/<int:id>/', views.view_appointment, name='view_appointment'),
    path('delete_appointment/<int:id>/', views.delete_appointment, name='delete_appointment'),
]
   