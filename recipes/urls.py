from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_recipe, name='add_recipe'),

    path('meal-plan/', views.meal_plan, name='meal_plan'),

]