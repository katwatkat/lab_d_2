from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import FoodEntryForm, FoodForm, GoalForm, NewFoodEntryForm
from .models import Food, FoodEntry, Goal


def get_goal():
    goal, created = Goal.objects.get_or_create(
        id=1, defaults={'period': 1, 'daily_calories': 1400, 'daily_protein': 120.0}
    )
    return goal


def show_errors(request, form):
    for field, errors in form.errors.items():
        for error in errors:
            messages.error(request, f"{field}: {error}")


def dashboard(request):
    today = timezone.localdate()
    entries = FoodEntry.objects.select_related('food').filter(date_logged=today).order_by('-id')

    total_calories = 0
    total_protein = 0
    total_carbs = 0
    total_fat = 0
    for entry in entries:
        total_calories += entry.calories
        total_protein += entry.protein
        total_carbs += entry.carbs
        total_fat += entry.fats

    meal_sections = []
    for meal_key, meal_label in FoodEntry.MEAL_CHOICES:
        meal_items = []
        meal_calories = 0
        meal_protein = 0
        for entry in entries:
            if entry.meal_type == meal_key:
                meal_items.append(entry)
                meal_calories += entry.calories
                meal_protein += entry.protein

        meal_sections.append({
            'key': meal_key,
            'label': meal_label,
            'items': meal_items,
            'calories': meal_calories,
            'protein': round(meal_protein, 1),
        })

    return render(request, 'meals/dashboard.html', {
        'today': today,
        'goal': get_goal(),
        'foods': Food.objects.all(),
        'meal_sections': meal_sections,
        'entry_form': FoodEntryForm(initial={'date_logged': today, 'amount': 100}),
        'food_form': FoodForm(),
        'consumed_calories': total_calories,
        'consumed_protein': round(total_protein, 1),
        'consumed_carbs': round(total_carbs, 1),
        'consumed_fat': round(total_fat, 1),
    })


def update_goal(request):
    if request.method == 'POST':
        form = GoalForm(request.POST, instance=get_goal())
        if form.is_valid():
            form.save()
        else:
            show_errors(request, form)
    return redirect('dashboard')


def add_entry(request):
    if request.method == 'POST':
        form = FoodEntryForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            show_errors(request, form)
    return redirect('dashboard')


def add_food(request):
    if request.method == 'POST':
        food_form = FoodForm(request.POST)
        entry_form = NewFoodEntryForm(request.POST)
        if food_form.is_valid() and entry_form.is_valid():
            food = food_form.save()
            entry = entry_form.save(commit=False)
            entry.food = food
            entry.save()
        else:
            show_errors(request, food_form)
            show_errors(request, entry_form)
    return redirect('dashboard')


def edit_entry(request, entry_id):
    entry = get_object_or_404(FoodEntry, id=entry_id)
    if request.method == 'POST':
        form = FoodEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = FoodEntryForm(instance=entry)
    return render(request, 'meals/edit_entry.html', {'form': form, 'entry': entry})


def delete_entry(request, entry_id):
    if request.method == 'POST':
        entry = get_object_or_404(FoodEntry, id=entry_id)
        entry.delete()
    return redirect('dashboard')
