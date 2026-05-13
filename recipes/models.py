from django.db import models

# Recipe Model
class Recipe(models.Model):

    name = models.CharField(max_length=100)

    ingredients = models.TextField()

    instructions = models.TextField()

    calories = models.IntegerField()

    def __str__(self):
        return self.name


# Meal Planner Model
class MealPlan(models.Model):

    day = models.CharField(max_length=50)

    breakfast = models.CharField(max_length=100)

    lunch = models.CharField(max_length=100)

    dinner = models.CharField(max_length=100)

    def __str__(self):
        return self.day