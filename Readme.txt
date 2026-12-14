LITTLE LEMON DJANGO REST FRAMEWORK CAPSTONE
===========================================

SETUP
1. Install Python 3.10+ and MySQL Server.
2. Create database: CREATE DATABASE littlelemon CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
3. Create/activate a virtual environment.
4. Run: pip install -r requirements.txt
5. Copy .env.example to .env and enter your MySQL credentials.
6. Run: python manage.py makemigrations
         python manage.py migrate
         python manage.py runserver

API PATHS (base URL: http://127.0.0.1:8000)
GET    /api/menu/                 List menu items (public)
POST   /api/menu/                 Create menu item (token required)
GET    /api/menu/{id}/            Retrieve menu item (public)
PUT    /api/menu/{id}/            Update menu item (token required)
PATCH  /api/menu/{id}/            Partial update menu item (token required)
DELETE /api/menu/{id}/            Delete menu item (token required)
GET    /api/bookings/             List bookings (token required)
POST   /api/bookings/             Create booking (token required)
GET    /api/bookings/{id}/        Retrieve booking (token required)
PUT    /api/bookings/{id}/        Update booking (token required)
PATCH  /api/bookings/{id}/       Partial update booking (token required)
DELETE /api/bookings/{id}/       Delete booking (token required)
POST   /api/register/             Register user and receive token
POST   /api/token/                Obtain token with username/password
GET    /api-auth/login/           Browsable API login

INSOMNIA
Register JSON: {"username":"reviewer1","email":"reviewer@example.com","password":"StrongPass123"}
Token JSON: {"username":"reviewer1","password":"StrongPass123"}
Menu JSON: {"title":"Greek Salad","price":"12.50","inventory":10}
Booking JSON: {"name":"Test Guest","no_of_guests":2,"booking_date":"2026-12-20","booking_slot":"18:00:00"}
For protected requests add header: Authorization: Token YOUR_TOKEN_VALUE

TESTS
Run: python manage.py test restaurant

NOTES
Menu reads are public; menu writes require authentication. All booking operations require authentication.
Registration creates a token. Do not upload .env or your virtual environment to GitHub.
This project has not been run against your local MySQL installation.
