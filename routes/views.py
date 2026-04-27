from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.urls import reverse
from django.views.decorators.http import require_POST

from .models import Route


def index(request):
    """List all routes"""
    routes = Route.objects.all()
    return render(request, 'routes/index.html', {'routes': routes})


def route_detail(request, route_id):
    """Show details for a single route"""
    route = get_object_or_404(Route, pk=route_id)
    passengers = route.passengers.all()
    is_booked = False
    if request.user.is_authenticated:
        is_booked = passengers.filter(pk=request.user.pk).exists()
    return render(request, 'routes/route_detail.html', {
        'route': route,
        'passengers': passengers,
        'is_booked': is_booked,
    })


@login_required
@require_POST
def book(request, route_id):
    """Book the logged-in user on the route (POST only)"""
    route = get_object_or_404(Route, pk=route_id)
    route.passengers.add(request.user)
    return redirect('routes:route_detail', route_id=route_id)


@login_required
@require_POST
def unbook(request, route_id):
    """Remove the logged-in user from the route (POST only)"""
    route = get_object_or_404(Route, pk=route_id)
    route.passengers.remove(request.user)
    return redirect('routes:route_detail', route_id=route_id)


def register(request):
    """Handle user registration"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('routes:index')
    else:
        form = UserCreationForm()
    return render(request, 'routes/register.html', {'form': form})
