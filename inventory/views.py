from django.contrib.auth import logout
from django.shortcuts import render, get_object_or_404, redirect
from .models import InventoryItem
from django import forms
from .forms import InventoryItemForm
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def logout_view(request):
    logout(request)
    return redirect('login')

    class Meta:
        model = InventoryItem
        fields = '__all__'

# Role check utility
def user_has_role(user, allowed_roles):
    if not user.is_authenticated:
        return False
    try:
        return user.userprofile.role in allowed_roles
    except Exception:
        return False

# List view with search and per-column filtering

@login_required(login_url='login')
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
    allowed_roles = ['level1', 'level3', 'admin']
    return render(request, 'inventory/inventory_list.html', {
        'items': items,
        'query': query,
        'filters': filters,
        'statuses': statuses,
        'years': years,
        'services': services,
        'owners': owners,
        'end_users': end_users,
        'allowed_roles': allowed_roles,
    })

# Detail view
@login_required(login_url='login')
def inventory_detail(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    return render(request, 'inventory/inventory_detail.html', {'item': item})

# Add item
@login_required(login_url='login')
def inventory_add(request):
    if not user_has_role(request.user, ['level1', 'level3', 'admin']):
        messages.error(request, 'You do not have permission to add items.')
        return redirect('inventory_list')
    if request.method == 'POST':
        form = InventoryItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = InventoryItemForm()
    return render(request, 'inventory/inventory_form.html', {'form': form, 'action': 'Add'})

# Edit item
@login_required(login_url='login')
def inventory_edit(request, pk):
    if not user_has_role(request.user, ['level1', 'level3', 'admin']):
        messages.error(request, 'You do not have permission to edit items.')
        return redirect('inventory_list')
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
@login_required(login_url='login')
def inventory_delete(request, pk):
    if not user_has_role(request.user, ['level1', 'level3', 'admin']):
        messages.error(request, 'You do not have permission to delete items.')
        return redirect('inventory_list')
    item = get_object_or_404(InventoryItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('inventory_list')
    return render(request, 'inventory/inventory_confirm_delete.html', {'item': item})

# User management views (Admin/Level 3 only)
from django.contrib.auth.models import User
from .models import UserProfile
from django.contrib.auth.hashers import make_password

@login_required(login_url='login')
def user_list(request):
    if not user_has_role(request.user, ['admin', 'level3']):
        messages.error(request, 'You do not have permission to manage users.')
        return redirect('inventory_list')
    users = User.objects.all().select_related('userprofile')
    return render(request, 'inventory/user_list.html', {'users': users})

@login_required(login_url='login')
def user_add(request):
    if not user_has_role(request.user, ['admin', 'level3']):
        messages.error(request, 'You do not have permission to add users.')
        return redirect('user_list')
    role_choices = UserProfile.ROLE_CHOICES
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        else:
            user = User.objects.create(username=username, email=email, password=make_password(password))
            UserProfile.objects.filter(user=user).update(role=role)
            messages.success(request, 'User created successfully.')
            return redirect('user_list')
    form = type('UserForm', (), {'username': '', 'email': '', 'role': 'level2'})()
    return render(request, 'inventory/user_form.html', {'form': form, 'role_choices': role_choices, 'action': 'Add'})

@login_required(login_url='login')
def user_edit(request, pk):
    if not user_has_role(request.user, ['admin', 'level3']):
        messages.error(request, 'You do not have permission to edit users.')
        return redirect('user_list')
    user = get_object_or_404(User, pk=pk)
    role_choices = UserProfile.ROLE_CHOICES
    if request.method == 'POST':
        email = request.POST.get('email')
        role = request.POST.get('role')
        user.email = email
        user.save()
        user.userprofile.role = role
        user.userprofile.save()
        messages.success(request, 'User updated successfully.')
        return redirect('user_list')
    form = type('UserForm', (), {'username': user.username, 'email': user.email, 'role': user.userprofile.role})()
    return render(request, 'inventory/user_form.html', {'form': form, 'role_choices': role_choices, 'action': 'Edit'})

@login_required(login_url='login')
def user_delete(request, pk):
    if not user_has_role(request.user, ['admin', 'level3']):
        messages.error(request, 'You do not have permission to delete users.')
        return redirect('user_list')
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('user_list')
    return render(request, 'inventory/user_confirm_delete.html', {'user': user})

# Custom login view with role selection
def login_view(request):
    from django.contrib.auth import authenticate, login
    from django.contrib.auth.models import User
    from .models import UserProfile
    error = False
    if request.method == 'POST':
        role = request.POST.get('role')
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(f"Login attempt: username={username}, password={'*' * len(password)}, role={role}")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            print(f"User authenticated: {user.username}")
            try:
                profile = user.userprofile
                print(f"UserProfile role in DB: {profile.role}")
                if profile.role == role:
                    print("Role matches. Logging in user.")
                    login(request, user)
                    print(f"Session key after login: {request.session.session_key}")
                    return redirect('inventory_list')
                else:
                    print("Role mismatch.")
                    error = True
            except UserProfile.DoesNotExist:
                print("UserProfile does not exist for user.")
                error = True
        else:
            print("Authentication failed.")
            error = True
        return render(request, 'login.html', {'form': {}, 'error': error})
    return render(request, 'login.html', {'form': {}, 'error': error})
