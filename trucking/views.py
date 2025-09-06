from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Truck
from .forms import TruckForm

# --- LOGIN & LOGOUT VIEWS ---

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('truck_list')  # redirect to truck list after login
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'trucking/login.html')  # make this template

def logout_view(request):
    logout(request)
    return redirect('login')

# --- TRUCK CRUD VIEWS ---

def truck_list(request):
    trucks = Truck.objects.all()
    return render(request, 'trucking/truck_list.html', {'trucks': trucks})

def truck_add(request):
    if request.method == "POST":
        form = TruckForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('truck_list')
    else:
        form = TruckForm()
    return render(request, 'trucking/truck_form.html', {'form': form})

def truck_edit(request, pk):
    truck = get_object_or_404(Truck, pk=pk)
    if request.method == "POST":
        form = TruckForm(request.POST, instance=truck)
        if form.is_valid():
            form.save()
            return redirect('truck_list')
    else:
        form = TruckForm(instance=truck)
    return render(request, 'trucking/truck_form.html', {'form': form})

def truck_delete(request, pk):
    truck = get_object_or_404(Truck, pk=pk)
    if request.method == "POST":
        truck.delete()
        return redirect('truck_list')
    return render(request, 'trucking/truck_confirm_delete.html', {'truck': truck})
