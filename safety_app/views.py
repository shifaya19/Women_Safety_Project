from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.http import JsonResponse
from .forms import UserRegistrationForm, EmergencyContactForm
from .models import EmergencyContact, Alert
import json

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def dashboard(request):
    contacts_count = EmergencyContact.objects.filter(user=request.user).count()
    alerts_count = Alert.objects.filter(user=request.user).count()
    context = {
        'contacts_count': contacts_count,
        'alerts_count': alerts_count,
    }
    return render(request, 'dashboard.html', context)

@login_required
def contact_list(request):
    contacts = EmergencyContact.objects.filter(user=request.user)
    return render(request, 'contacts.html', {'contacts': contacts})

@login_required
def add_contact(request):
    if request.method == 'POST':
        form = EmergencyContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.user = request.user
            contact.save()
            return redirect('contact_list')
    else:
        form = EmergencyContactForm()
    return render(request, 'contact_form.html', {'form': form, 'title': 'Add Emergency Contact'})

@login_required
def edit_contact(request, pk):
    contact = get_object_or_404(EmergencyContact, pk=pk, user=request.user)
    if request.method == 'POST':
        form = EmergencyContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contact_list')
    else:
        form = EmergencyContactForm(instance=contact)
    return render(request, 'contact_form.html', {'form': form, 'title': 'Edit Emergency Contact'})

@login_required
def delete_contact(request, pk):
    contact = get_object_or_404(EmergencyContact, pk=pk, user=request.user)
    if request.method == 'POST':
        contact.delete()
        return redirect('contact_list')
    return render(request, 'contact_confirm_delete.html', {'contact': contact})

@login_required
def sos(request):
    return render(request, 'sos.html')

@login_required
def trigger_sos(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            lat = data.get('latitude')
            lng = data.get('longitude')
            if lat and lng:
                Alert.objects.create(
                    user=request.user,
                    latitude=lat,
                    longitude=lng,
                    status='active'
                )
                return JsonResponse({'status': 'success', 'message': 'SOS Alert sent successfully! Location captured.'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})

@login_required
def live_map(request):
    latest_alert = Alert.objects.filter(user=request.user).order_by('-timestamp').first()
    return render(request, 'map.html', {'alert': latest_alert})

@login_required
def alert_history(request):
    alerts = Alert.objects.filter(user=request.user).order_by('-timestamp')
    return render(request, 'history.html', {'alerts': alerts})
