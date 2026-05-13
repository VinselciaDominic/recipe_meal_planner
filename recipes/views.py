from django.shortcuts import render, redirect
from .models import Recipe, MealPlan

# Home Page
def home(request):

    recipes = Recipe.objects.all()

    return render(
        request,
        'home.html',
        {'recipes': recipes}
    )

# Add Recipe
def add_recipe(request):

    if request.method == 'POST':

        name = request.POST['name']

        ingredients = request.POST['ingredients']

        instructions = request.POST['instructions']

        calories = request.POST['calories']

        Recipe.objects.create(
            name=name,
            ingredients=ingredients,
            instructions=instructions,
            calories=calories
        )

        return redirect('/')

    return render(request, 'add_recipe.html')

# Meal Planner
def meal_plan(request):

    meals = MealPlan.objects.all()

    return render(
        request,
        'meal_plan.html',
        {'meals': meals}
    )