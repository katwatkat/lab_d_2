from django import forms
from .models import Food, FoodEntry, Goal


class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['period', 'daily_calories', 'daily_protein']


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