from django.db import models
from django.utils import timezone


class Goal(models.Model):
    PERIOD_CHOICES = [
        (7, '1 Week'),
        (30, '1 Month'),
        (180, '6 Months'),
        (365, '1 Year'),
    ]
    period = models.PositiveIntegerField(choices=PERIOD_CHOICES, default=7)
    daily_calories = models.PositiveIntegerField(default=2000)
    daily_protein = models.FloatField(default=150.0)

    @property
    def period_calories(self):
        return self.daily_calories * self.period

    @property
    def period_protein(self):
        return round(self.daily_protein * self.period, 1)


class Food(models.Model):
    UNIT_CHOICES = [
        ('g', 'g (grams)'),
        ('ml', 'ml (milliliters)'),
    ]

    # Identity & Base Unit (all nutrition facts are per 100g / 100ml)
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100, blank=True, default='')
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='g')

    # Nutrition Facts per 100g / 100ml
    calories = models.FloatField(help_text="kcal per 100g/ml")
    protein = models.FloatField(default=0.0)
    carbs = models.FloatField(default=0.0)
    fats = models.FloatField(default=0.0)

    saturated_fat = models.FloatField(default=0.0)
    polyunsaturated_fat = models.FloatField(default=0.0)
    monounsaturated_fat = models.FloatField(default=0.0)
    trans_fat = models.FloatField(default=0.0)

    fiber = models.FloatField(default=0.0)
    sugar = models.FloatField(default=0.0)
    cholesterol = models.FloatField(default=0.0)
    sodium = models.FloatField(default=0.0)
    potassium = models.FloatField(default=0.0)

    def __str__(self):
        brand_str = f" ({self.brand})" if self.brand else ""
        return f"{self.name}{brand_str} — {round(self.calories)} kcal / 100{self.unit}"


class FoodEntry(models.Model):
    MEAL_CHOICES = [
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
        ('Snack', 'Snacks / Other'),
    ]

    food = models.ForeignKey(Food, on_delete=models.CASCADE, related_name='entries')
    meal_type = models.CharField(max_length=20, choices=MEAL_CHOICES, default='Breakfast')
    amount = models.FloatField(default=100.0, help_text="Amount in g or ml")
    date_logged = models.DateField(default=timezone.now)

    @property
    def factor(self):
        return self.amount / 100.0

    @property
    def calories(self):
        return round(self.food.calories * self.factor)

    @property
    def protein(self):
        return round(self.food.protein * self.factor, 1)

    @property
    def carbs(self):
        return round(self.food.carbs * self.factor, 1)

    @property
    def fats(self):
        return round(self.food.fats * self.factor, 1)

    @property
    def saturated_fat(self):
        return round(self.food.saturated_fat * self.factor, 1)

    @property
    def fiber(self):
        return round(self.food.fiber * self.factor, 1)

    @property
    def sugar(self):
        return round(self.food.sugar * self.factor, 1)

    @property
    def sodium(self):
        return round(self.food.sodium * self.factor, 1)

    def __str__(self):
        return f"{self.food.name} ({self.amount}{self.food.unit})"