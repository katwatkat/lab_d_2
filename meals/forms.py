from django import forms
from .models import Food, FoodEntry, Goal


class GoalForm(forms.ModelForm):
    daily_calories = forms.IntegerField(min_value=0, max_value=20000)

    class Meta:
        model = Goal
        fields = ['daily_calories']


class FoodForm(forms.ModelForm):
    class Meta:
        model = Food
        exclude = []


class FoodEntryForm(forms.ModelForm):
    class Meta:
        model = FoodEntry
        fields = ['food', 'meal_type', 'amount', 'date_logged']
        widgets = {
            'date_logged': forms.DateInput(attrs={'type': 'date'}),
        }


class NewFoodEntryForm(forms.ModelForm):
    class Meta:
        model = FoodEntry
        fields = ['meal_type', 'amount', 'date_logged']
