from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import FoodEntryForm, FoodForm
from .models import Food, FoodEntry, Goal


def dashboard(request):
    today = timezone.now().date()
    goal, _ = Goal.objects.get_or_create(
        id=1, defaults={'period': 1, 'daily_calories': 1400, 'daily_protein': 120.0}
    )

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'update_goal':
            daily_cal = request.POST.get('daily_calories')
            if daily_cal and daily_cal.isdigit():
                goal.daily_calories = int(daily_cal)
                goal.save()

        elif action == 'create_food':
            food_form = FoodForm(request.POST)
            if food_form.is_valid():
                new_food = food_form.save()
                FoodEntry.objects.create(
                    food=new_food,
                    meal_type=request.POST.get('meal_type', 'Breakfast'),
                    amount=float(request.POST.get('amount') or 100.0),
                    date_logged=request.POST.get('date_logged') or today,
                )

        else:
            entry_form = FoodEntryForm(request.POST)
            if entry_form.is_valid():
                entry_form.save()

        return redirect('dashboard')

    entries = (
        FoodEntry.objects.select_related('food')
        .filter(date_logged=today)
        .order_by('-id')
    )

    meal_sections = []
    for meal_key, meal_label in FoodEntry.MEAL_CHOICES:
        meal_items = [e for e in entries if e.meal_type == meal_key]
        meal_sections.append({
            'key': meal_key,
            'label': meal_label,
            'items': meal_items,
            'calories': sum(e.calories for e in meal_items),
            'protein': round(sum(e.protein for e in meal_items), 1),
        })

    return render(request, 'meals/dashboard.html', {
        'meal_sections': meal_sections,
        'foods': Food.objects.all().order_by('name'),
        'goal': goal,
        'entry_form': FoodEntryForm(initial={'date_logged': today, 'amount': 100}),
        'food_form': FoodForm(),
        'today': today,
        'consumed_calories': sum(e.calories for e in entries),
        'consumed_protein': round(sum(e.protein for e in entries), 1),
        'consumed_carbs': round(sum(e.carbs for e in entries), 1),
        'consumed_fat': round(sum(e.fats for e in entries), 1),
    })


def edit_entry(request, entry_id):
    entry = get_object_or_404(FoodEntry, id=entry_id)
    form = FoodEntryForm(request.POST or None, instance=entry)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'meals/edit_entry.html', {'form': form, 'entry': entry})


def delete_entry(request, entry_id):
    if request.method == 'POST':
        get_object_or_404(FoodEntry, id=entry_id).delete()
    return redirect('dashboard')