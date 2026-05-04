from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from .models import Event, Booking
from .forms import UserRegistrationForm, EventForm

def home(request):
    """Home page displaying all events"""
    events = Event.objects.all().order_by('date')
    return render(request, 'event/home.html', {'events': events})

def event_detail(request, event_id):
    """Detail page for a specific event"""
    event = get_object_or_404(Event, id=event_id)
    user_booked = False
    if request.user.is_authenticated:
        user_booked = Booking.objects.filter(user=request.user, event=event, status='confirmed').exists()
    return render(request, 'event/event_detail.html', {'event': event, 'user_booked': user_booked})

@login_required
def book_event(request, event_id):
    """Book an event"""
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        booking, created = Booking.objects.get_or_create(
            user=request.user,
            event=event,
            defaults={'status': 'confirmed'}
        )
        if created:
            messages.success(request, f'Successfully booked {event.title}!')
        else:
            messages.info(request, 'You have already booked this event.')
        return redirect('event_detail', event_id=event_id)
    return redirect('event_detail', event_id=event_id)

@login_required
def cancel_booking(request, event_id):
    """Cancel a booking"""
    event = get_object_or_404(Event, id=event_id)
    booking = Booking.objects.filter(user=request.user, event=event, status='confirmed').first()
    if booking:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, f'Booking for {event.title} cancelled.')
    else:
        messages.error(request, 'No active booking found for this event.')
    return redirect('event_detail', event_id=event_id)

@login_required
def user_dashboard(request):
    """User dashboard showing their bookings"""
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'event/user_dashboard.html', {'bookings': bookings})

@staff_member_required
def admin_dashboard(request):
    """Admin dashboard with summary"""
    total_users = User.objects.count()
    total_events = Event.objects.count()
    total_bookings = Booking.objects.filter(status='confirmed').count()
    recent_bookings = Booking.objects.filter(status='confirmed').order_by('-booking_date')[:10]
    return render(request, 'event/admin_dashboard.html', {
        'total_users': total_users,
        'total_events': total_events,
        'total_bookings': total_bookings,
        'recent_bookings': recent_bookings,
    })

@staff_member_required
def manage_events(request):
    """Admin view to manage events"""
    events = Event.objects.all()
    return render(request, 'event/manage_events.html', {'events': events})

@staff_member_required
def add_event(request):
    """Add a new event"""
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event added successfully!')
            return redirect('manage_events')
    else:
        form = EventForm()
    return render(request, 'event/add_event.html', {'form': form})

@staff_member_required
def edit_event(request, event_id):
    """Edit an existing event"""
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully!')
            return redirect('manage_events')
    else:
        form = EventForm(instance=event)
    return render(request, 'event/edit_event.html', {'form': form, 'event': event})

@staff_member_required
def delete_event(request, event_id):
    """Delete an event"""
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully!')
        return redirect('manage_events')
    return render(request, 'event/delete_event.html', {'event': event})

@staff_member_required
def manage_bookings(request):
    """Admin view to manage bookings"""
    bookings = Booking.objects.all().order_by('-booking_date')
    return render(request, 'event/manage_bookings.html', {'bookings': bookings})

@staff_member_required
def manage_users(request):
    """Admin view to manage users"""
    users = User.objects.all()
    return render(request, 'event/manage_users.html', {'users': users})

def register(request):
    """User registration"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    return render(request, 'event/register.html', {'form': form})

def user_login(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials.')
    return render(request, 'event/login.html')

def user_logout(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')