from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('quiz/', views.quiz_page, name='quiz'),
    path('result/<str:result_type>/', views.result_page, name='result'),
]
