from django.shortcuts import render, get_object_or_404, redirect
from .models import InventoryItem
from django import forms
from django.db.models import Q

class InventoryItemForm(forms.ModelForm):
    class Meta:
        model = InventoryItem
        fields = '__all__'

# List view with search and per-column filtering

def inventory_list(request):
    query = request.GET.get('q', '')
    filters = {
        'year_awarded': request.GET.get('year_awarded', ''),
        'status': request.GET.get('status', ''),
        'project_name': request.GET.get('project_name', ''),
        'project_owner': request.GET.get('project_owner', ''),
        'end_user': request.GET.get('end_user', ''),
        'contract_no': request.GET.get('contract_no', ''),
        'service': request.GET.get('service', ''),
        'start_date': request.GET.get('start_date', ''),
        'end_date': request.GET.get('end_date', ''),
    }
    items = InventoryItem.objects.all()
    if query:
        items = items.filter(
            Q(project_name__icontains=query) |
            Q(contract_no__icontains=query) |
            Q(project_owner__icontains=query) |
            Q(end_user__icontains=query) |
            Q(service__icontains=query) |
            Q(status__icontains=query)
        )
    # Apply per-column filters
    if filters['year_awarded']:
        items = items.filter(year_awarded=filters['year_awarded'])
    if filters['status']:
        items = items.filter(status__icontains=filters['status'])
    if filters['project_name']:
        items = items.filter(project_name__icontains=filters['project_name'])
    if filters['project_owner']:
        items = items.filter(project_owner__icontains=filters['project_owner'])
    if filters['end_user']:
        items = items.filter(end_user__icontains=filters['end_user'])
    if filters['contract_no']:
        items = items.filter(contract_no__icontains=filters['contract_no'])
    if filters['service']:
        items = items.filter(service__icontains=filters['service'])
    if filters['start_date']:
        items = items.filter(start_date__icontains=filters['start_date'])
    if filters['end_date']:
        items = items.filter(end_date__icontains=filters['end_date'])
    items = items.order_by('-year_awarded', '-id')
    # For dropdowns, get unique values for each field
    statuses = InventoryItem.objects.values_list('status', flat=True).distinct()
    years = InventoryItem.objects.values_list('year_awarded', flat=True).distinct().order_by('-year_awarded')
    services = InventoryItem.objects.values_list('service', flat=True).distinct()
    owners = InventoryItem.objects.values_list('project_owner', flat=True).distinct()
    end_users = InventoryItem.objects.values_list('end_user', flat=True).distinct()
    return render(request, 'inventory/inventory_list.html', {
        'items': items,
        'query': query,
        'filters': filters,
        'statuses': statuses,
        'years': years,
        'services': services,
        'owners': owners,
        'end_users': end_users,
    })

# Detail view
def inventory_detail(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    return render(request, 'inventory/inventory_detail.html', {'item': item})

# Add item
def inventory_add(request):
    if request.method == 'POST':
        form = InventoryItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = InventoryItemForm()
    return render(request, 'inventory/inventory_form.html', {'form': form, 'action': 'Add'})

# Edit item
def inventory_edit(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    if request.method == 'POST':
        form = InventoryItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('inventory_detail', pk=pk)
    else:
        form = InventoryItemForm(instance=item)
    return render(request, 'inventory/inventory_form.html', {'form': form, 'action': 'Edit'})

# Delete item
def inventory_delete(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('inventory_list')
    return render(request, 'inventory/inventory_confirm_delete.html', {'item': item})
