from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Stat
from .forms import StatForm

def dashboard(request):
    stats = Stat.objects.all()
    return render(request, 'dashboard.html', {'stats': stats})

def create(request):
    if request.method == 'POST':
        form = StatForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = StatForm()
    return render(request, 'create.html', {'form': form})

from django.http import JsonResponse

def stats_json(request):
    stats = Stat.objects.all()
    data = {
        'labels': [s.label for s in stats],
        'values': [s.value for s in stats],
    }
    return JsonResponse(data)

from django.shortcuts import get_object_or_404, redirect, render

def edit(request, pk):
    stat = get_object_or_404(Stat, pk=pk)
    if request.method == 'POST':
        stat.label = request.POST.get('label', '').strip()
        stat.value = int(request.POST.get('value', 0))
        stat.save()
        return redirect('dashboard')
    return render(request, 'edit.html', {'stat': stat})

def delete(request, pk):
    stat = get_object_or_404(Stat, pk=pk)
    if request.method == 'POST':
        stat.delete()
    return redirect('dashboard')