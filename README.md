# Vehicle Rental System

This is a Django-based web application for managing a vehicle rental service. The system allows users to register, browse available vehicles, book vehicles, and make payments. Companies can register their vehicles, and administrators can manage the platform.

## Features
- User registration and login
- Company registration and vehicle management
- Vehicle booking and booking management
- Payment processing
- Responsive UI with Bootstrap

## Project Structure
- `Rental_App/` - Main Django app containing models, views, URLs, and migrations
- `templates/` - HTML templates for the frontend
- `static/` - Static files (CSS, JS, images)
- `Vehicle_Rental_System/` - Django project settings and configuration
- `db.sqlite3` - SQLite database file
- `manage.py` - Django management script

## Setup Instructions
1. **Clone the repository**
2. **Install dependencies**:
   - Ensure you have Python 3.8+
   - Install Django: `pip install django`
3. **Apply migrations**:
   - `python manage.py migrate`
4. **Run the development server**:
   - `python manage.py runserver`
5. **Access the app**:
   - Open `http://127.0.0.1:8000/` in your browser

## Screenshots
Screenshots of the application UI are available in the `Screens.docx` file.

## License
This project is for educational purposes.
