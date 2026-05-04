# Event Management System

A full-stack event management system built with Django.

## Features

- User authentication (register, login, logout)
- Admin dashboard with event and booking management
- User dashboard for viewing bookings
- Event listing and booking system
- Responsive design with modern UI

## Setup Instructions

1. Install dependencies (if needed):
   ```
   pip install django pillow
   ```

2. Run migrations:
   ```
   python manage.py migrate
   ```

3. Create superuser:
   ```
   python manage.py createsuperuser
   ```

4. Collect static files:
   ```
   python manage.py collectstatic
   ```

5. Run the server:
   ```
   python manage.py runserver
   ```

6. Access the application at http://127.0.0.1:8000/

## Admin Access

- Username: admin
- Password: admin123
- Or use the superuser you created

## Project Structure

- `event/models.py`: Event and Booking models
- `event/views.py`: All view functions
- `event/urls.py`: URL routing
- `event/forms.py`: Django forms
- `templates/event/`: HTML templates
- `static/css/style.css`: CSS styling

## Models

### Event
- title: CharField
- description: TextField
- date: DateField
- time: TimeField
- location: CharField
- price: DecimalField
- image: ImageField (optional)

### Booking
- user: ForeignKey to User
- event: ForeignKey to Event
- booking_date: DateTimeField
- status: CharField (confirmed, cancelled, pending)

## Views

- Home: List all events
- Event Detail: Show event info and booking options
- Book/Cancel: Handle bookings
- User Dashboard: Show user's bookings
- Admin Dashboard: Summary and management links
- CRUD operations for events (admin only)
- User management (admin only)

## Security

- Login required for booking and dashboard
- Staff member required for admin features
- CSRF protection on forms
- Input validation

## Technologies Used

- Django 5.1
- HTML/CSS
- SQLite database
- Pillow for image handling