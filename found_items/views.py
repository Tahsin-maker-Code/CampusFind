from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import FoundItem
from lost_items.models import LostItem
from .forms import ItemForm

KIND = 'Found'
APP = 'found_items'
OTHER = 'lost_items'

def item_list(request):
    items = FoundItem.objects.select_related('category').order_by('-id')
    return render(request, 'item_list.html', {'items': items, 'kind': KIND, 'app': APP})

def item_detail(request, pk):
    item = get_object_or_404(FoundItem, pk=pk)
    # Same category and at least one shared name word. No AI required.
    words = [word for word in item.name.split() if len(word) >= 2]
    query = Q(name__iexact=item.name)
    for word in words:
        query |= Q(name__icontains=word)
    matches = LostItem.objects.filter(category_id=item.category_id).filter(query).order_by('-id')
    return render(request, 'item_detail.html', {'item': item, 'matches': matches, 'kind': KIND, 'app': APP, 'other': OTHER})

def item_create(request):
    form = ItemForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        item = form.save()
        return redirect(APP + ':detail', pk=item.pk)
    return render(request, 'item_form.html', {'form': form, 'title': 'Report ' + KIND + ' Item'})

def item_update(request, pk):
    item = get_object_or_404(FoundItem, pk=pk)
    form = ItemForm(request.POST or None, request.FILES or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        item = form.save()
        return redirect(APP + ':detail', pk=item.pk)
    return render(request, 'item_form.html', {'form': form, 'title': 'Edit ' + KIND + ' Item'})

def item_delete(request, pk):
    item = get_object_or_404(FoundItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect(APP + ':list')
    return render(request, 'item_delete.html', {'item': item, 'kind': KIND, 'app': APP})
