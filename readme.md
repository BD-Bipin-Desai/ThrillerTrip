# ThrillerTrip — Tour Management & Booking System

ThrillerTrip is a beginner-friendly Tour Management & Booking System developed using Django Framework.  
This project allows tourists to explore tour packages, make bookings, give reviews, and simulate payments.

---

# Project Preview

ThrillerTrip helps users:

- Explore tour packages
- Book tours online
- Manage bookings
- Submit reviews and ratings
- Contact tour management
- Simulate tour payments

---

# Technologies Used

## Backend

- Python
- Django Framework
- SQLite Database

## Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

## Other Tools

- Pillow (Image Upload Support)
- Bootstrap Icons
- Google Maps Embed

---

# User Roles

## 1. Admin

Admin can:

- Manage all users
- Manage all tours
- View bookings
- View contact inquiries
- Manage reviews
- Access Django Admin Panel

---

## 2. Tourist/User

Tourists can:

- Register/Login
- Explore tours
- Search tours
- Book tours
- Make payments
- View booking history
- Submit reviews and ratings
- Contact support

---

## 3. Tour Operator

Tour Operators can:

- Add tour packages
- Update tours
- Delete tours
- Manage their own tours

---

# Main Features

## Authentication System

- User Registration
- Login & Logout
- Role-Based Authentication

---

## Tour Package Management

- Add Tour
- Edit Tour
- Delete Tour
- Tour Details
- Tour Images

---

## Booking System

- Create Booking
- Cancel Booking
- Booking History
- Booking Confirmation

---

## Payment System

- Simulated Payment Gateway
- Payment Status
- Payment Success Page

---

## Review & Rating System

- Add Reviews
- Star Ratings
- Average Rating

---

## Search & Filter

- Search tours by keyword
- Filter tours by location

---

## Contact System

- Contact Inquiry Form
- Admin Inquiry Management
- Google Map Integration

---

# Project Structure

```text
ThrillerTrip/
│
├── accounts/
├── tours/
├── bookings/
├── core/
├── templates/
├── static/
├── media/
├── db.sqlite3
└── manage.py
```

---

# Installation & Setup

## 1. Clone Project

```bash
git clone https://github.com/BD-Bipin-Desai/ThrillerTrip.git
```

OR download ZIP file.

---

## 2. Open Project Folder

```bash
cd ThrillerTrip
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

---

## 4. Install Requirements

```bash
pip install django pillow
```

---

## 5. Run Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

## 6. Create Superuser

```bash
python manage.py createsuperuser
```

---

## 7. Run Development Server

```bash
python manage.py runserver
```

---

# Open Project

Open browser:

```text
http://127.0.0.1:8000/
```

Admin Panel:

```text
http://127.0.0.1:8000/admin/
```

---

# Screenshots

Add project screenshots here after uploading images.

Example:

- Home Page
- Tour Page
- Booking Page
- Dashboard
- Contact Page

---

# Future Improvements

- Real Payment Gateway
- Email Notifications
- REST API
- JWT Authentication
- Tour Categories
- Wishlist System

---

# Learning Outcomes

This project helped in learning:

- Django Models
- Views & Templates
- Authentication
- CRUD Operations
- Role-Based Access
- Form Handling
- Database Integration
- Bootstrap UI Design

---

# Author

Developed by:
Bipin Desai

---
