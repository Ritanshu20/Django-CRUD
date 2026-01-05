from rest_framework import viewsets
from django.shortcuts import render, redirect, get_object_or_404
from django.forms import ModelForm
from .models import Item
from .serializers import ItemSerializer


# REST API ViewSet
class ItemViewSet(viewsets.ModelViewSet):
    """
    ViewSet for CRUD operations on Item model via REST API.
    Provides list, create, retrieve, update, and destroy actions.
    """
    queryset = Item.objects.all().order_by('-created_at')
    serializer_class = ItemSerializer


# Frontend Views
class ItemForm(ModelForm):
    class Meta:
        model = Item
        fields = '__all__'


def item_list(request):
    """Display list of all items"""
    items = Item.objects.all().order_by('-created_at')
    return render(request, 'api/item_list.html', {'items': items})


def item_create(request):
    """Create a new item"""
    form = ItemForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('item-list')
    return render(request, 'api/item_form.html', {'form': form, 'title': 'Add New Item'})


def item_update(request, id):
    """Update an existing item"""
    item = get_object_or_404(Item, id=id)
    form = ItemForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect('item-list')
    return render(request, 'api/item_form.html', {'form': form, 'title': 'Update Item'})


def item_delete(request, id):
    """Delete an item"""
    item = get_object_or_404(Item, id=id)
    if request.method == 'POST':
        item.delete()
        return redirect('item-list')
    return render(request, 'api/delete.html', {'item': item})
