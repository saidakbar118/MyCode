from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/submit/', views.submit_contact, name='submit_contact'),
    path('contact/form/', views.contact_form_view, name='contact_form'),
    path('portfolio/', views.portfolio_list, name='portfolio_list'),
    path('portfolio/<int:pk>/', views.portfolio_detail, name='portfolio_detail'),
    path('portfolio/add/', views.add_portfolio, name='add_portfolio'),
]