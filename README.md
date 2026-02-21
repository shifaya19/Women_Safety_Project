# Smart Women Safety Device

An emergency contact & live location tracking system web application built with Python, Django, Bootstrap 5, and Leaflet.js.

## Features
- **User Authentication:** Registration, login, and secure dashboard.
- **Emergency Contacts:** CRUD (Create, Read, Update, Delete) for trusted emergency contacts.
- **SOS Alert System:** A prominent red SOS button that captures the user's live geolocation using the HTML5 Geolocation API and saves it.
- **Live Location Tracking:** Displays the SOS alert location on an interactive Leaflet.js map.
- **Alert History:** Log of past SOS alerts with links to Google Maps.
- **Aesthetic UI:** Modern, responsive, soft pastel design.

## Prerequisites
- Python 3.8+
- pip (Python Package Installer)

## Installation & Setup

1. **Clone or Extract the Project**
   Make sure you are in the project root directory `Women_Safety_Project`.

2. **Activate the Virtual Environment (Optional but recommended)**
   ```powershell
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply Database Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a Superuser (Admin) (Optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the Development Server**
   ```bash
   python manage.py runserver
   ```

7. **Access the App**
   Open your browser and navigate to: `http://127.0.0.1:8000/`

## Project Folder Structure

```
Women_Safety_Project/
│
├── requirements.txt            # Python dependencies
├── README.md                   # Setup instructions (this file)
├── db.sqlite3                  # SQLite Database
├── manage.py                   # Django CLI
│
├── safety_project/             # Main Django Project folder
│   ├── asgi.py
│   ├── settings.py             # Project settings (Installed apps, Templates, Static)
│   ├── urls.py                 # Root URL configuration
│   └── wsgi.py
│
├── safety_app/                 # Main Django Application
│   ├── admin.py                # Admin panel configurations
│   ├── apps.py
│   ├── forms.py                # Custom ModelForms (Register, Contact)
│   ├── models.py               # Database Models (User, EmergencyContact, Alert)
│   ├── tests.py                
│   ├── urls.py                 # App specific URL routes
│   └── views.py                # View logic for pages and SOS trigger
│
├── static/                     # Static files
│   └── css/
│       └── style.css           # Custom pastel styling & animations
│
└── templates/                  # HTML Templates
    ├── base.html               # Base layout with navbar
    ├── home.html               # Landing page
    ├── login.html
    ├── register.html
    ├── dashboard.html          # User dashboard
    ├── contacts.html           # List of contacts
    ├── contact_form.html       # Add/Edit context
    ├── contact_confirm_delete.html 
    ├── sos.html                # SOS Big Red Button & Geolocation JS
    ├── map.html                # Leaflet.js map integration
    └── history.html            # Alert history logs
```

## Note on Geolocation
Some modern browsers restrict location access on non-secure connections (`http://`). While testing locally on `localhost` or `127.0.0.1`, geolocation generally works. However, for a production environment, you must serve the site over HTTPS for the browser to allow location access.

## Admin Panel Customization
You can log in to the Django Admin interface at `http://127.0.0.1:8000/admin/` using your superuser credentials to manage Users, Emergency Contacts, and Alerts directly.
