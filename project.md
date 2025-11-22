# Smart Health Portal

## Overview
A comprehensive dark-themed full-stack health and fitness web application built with Python Flask backend and Bootstrap 5 frontend. The portal combines health awareness, fitness tracking, personalized diet plans, and wellness management.

## Project Details
- **Project Name**: Smart Health Portal
- **Type**: Full-Stack Web Application
- **Theme**: Dark Theme with Neon Glow Effects

## Tech Stack
### Frontend
- HTML5, CSS3
- Bootstrap 5 (Dark Theme)
- JavaScript (ES6+)
- AOS (Animate On Scroll) Library
- Font Awesome Icons

### Backend
- Python 3.11
- Flask Web Framework
- Flask-CORS
- Flask-Login (User session management)
- Flask-Bcrypt (Password hashing)
- Flask-WTF (Form validation)
- SQLite Database
- Pillow (Image/file processing)

### External APIs
- newsdata.io - Health news and awareness
- OpenAI API - AI-powered diet recommendations
- YouTube - Video tutorials

## Features Implemented

### 1. Home Page
- Animated hero section with floating cards
- Feature overview cards
- Call-to-action sections
- Responsive design

### 2. Health Awareness Section
- Auto-updating health tips from newsdata.io API
- Interactive card layout
- Read more links to full articles

### 3. Yoga Section
- 6 yoga postures with descriptions
- Benefits of each pose
- YouTube tutorial links
- Responsive grid layout

### 4. Gym/Exercise Section
- 6 gym exercises (Push-ups, Squats, Deadlift, Plank, Lunges, Pull-ups)
- Target muscle groups
- Video tutorial links
- Professional exercise descriptions

### 5. Health Calculators
- BMI Calculator
- BMR Calculator
- Calorie Calculator
- Body Fat Calculator
- Tabbed interface
- Instant calculations via Python Flask backend

### 6. AI Diet Bot
- Personalized diet plan generation
- Inputs: Height, Weight, Age, Gender, Goal
- OpenAI-powered recommendations
- Printable diet plans

### 7. About Page
- Project mission and purpose
- Tech stack details
- Feature overview
- Team credits (Group G49)

### 8. Contact Page
- Contact form with database storage
- Contact information display
- Social media links
- Form validation

### 9. Authentication System
- User registration with email validation
- Secure login with bcrypt password hashing
- Flask-Login session management
- Role-based authentication (Admin, Doctor, Patient)
- Password strength enforcement
- Flash messages for user feedback

### 10. Patient Dashboard
- View health records and prescriptions
- Download prescription files
- Book appointments with doctors
- View appointment status (Pending/Approved/Rejected)
- Filter doctors by specialization
- Statistics cards showing record count, appointments, available doctors

### 11. Doctor Dashboard
- Patient management
- Add patient health records with diagnosis and treatment
- Upload prescription files (PDF/Images)
- Manage appointment requests
- Approve or reject patient appointments
- View patient contact information
- Track total patients and pending appointments

### 12. Admin Dashboard
- System overview with user statistics
- User management (view all users)
- Delete users (except admin accounts)
- View recent appointments
- Monitor total doctors, patients, and appointments
- Track system growth

## Project Structure
```
/
├── app.py                      # Main Flask application
├── health_portal.db            # SQLite database
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navbar & footer
│   ├── index.html             # Home page
│   ├── awareness.html         # Health awareness
│   ├── yoga.html              # Yoga postures
│   ├── gym.html               # Gym exercises
│   ├── calculators.html       # Health calculators
│   ├── diet_bot.html          # Diet chatbot
│   ├── about.html             # About page
│   ├── contact.html           # Contact page
│   ├── login.html             # User login
│   ├── register.html          # User registration
│   ├── patient_dashboard.html # Patient dashboard
│   ├── doctor_dashboard.html  # Doctor dashboard
│   └── admin_dashboard.html   # Admin dashboard
├── static/
│   ├── css/
│   │   └── style.css          # Dark theme with neon effects
│   ├── js/
│   │   └── calculators.js     # Calculator logic
│   └── prescriptions/         # Uploaded prescription files
├── .env                       # Environment variables
└── requirements.txt           # Python dependencies
```

## Environment Variables
- `SESSION_SECRET`: Flask session secret key
- `NEWSDATA_API_KEY`: (Optional) API key for newsdata.io
- `OPENAI_API_KEY`: (Optional) API key for OpenAI

**Note**: The app provides fallback data when API keys are not configured.

## Database Schema

### users table
- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- name (TEXT NOT NULL)
- email (TEXT UNIQUE NOT NULL)
- password (TEXT NOT NULL) - Bcrypt hashed
- role (TEXT) - 'admin', 'doctor', or 'patient'
- created_at (TIMESTAMP DEFAULT CURRENT_TIMESTAMP)

### patients table
- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- user_id (INTEGER FOREIGN KEY)
- age (INTEGER)
- gender (TEXT)
- contact (TEXT)
- address (TEXT)
- created_at (TIMESTAMP)

### doctors table
- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- user_id (INTEGER FOREIGN KEY)
- specialization (TEXT)
- contact (TEXT)
- experience (INTEGER)
- created_at (TIMESTAMP)

### patient_records table
- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- patient_id (INTEGER FOREIGN KEY)
- doctor_id (INTEGER FOREIGN KEY)
- disease (TEXT)
- diagnosis (TEXT)
- treatment (TEXT)
- prescription_file (TEXT) - Filename of uploaded prescription
- created_at (TIMESTAMP)

### appointments table
- id (INTEGER PRIMARY KEY AUTOINCREMENT)
- patient_id (INTEGER FOREIGN KEY)
- doctor_id (INTEGER FOREIGN KEY)
- date (DATE)
- time (TIME)
- reason (TEXT)
- status (TEXT) - 'pending', 'approved', or 'rejected'
- created_at (TIMESTAMP)

### contacts table
- id (INTEGER PRIMARY KEY)
- name (TEXT)
- email (TEXT)
- message (TEXT)
- created_at (TIMESTAMP)

## Development Team
**Group G49** - Zeal College of Engineering & Research, Pune

### Team Members
- Wagh Bhagesh [C02348]
- Waghode Sakshi [C02349]
- Wakode Abhishek [C02350]
- Walhekar Soham [C02351]
- Wani Vaibhav [C02352]

**Project Guide**: Prof. Seema V. Bhujade

## Design Features
- Dark theme (#0a0a0a background)
- Cyan/green neon glow effects
- Smooth scroll animations
- Hover effects on cards and buttons
- Fully responsive (mobile-first design)
- AOS animations throughout

## API Endpoints

### Public Routes
- `GET /` - Home page
- `GET /awareness` - Health awareness page
- `GET /yoga` - Yoga section
- `GET /gym` - Gym exercises
- `GET /calculators` - Health calculators
- `GET /diet-bot` - Diet chatbot
- `GET /about` - About page
- `GET /contact` - Contact page
- `GET /login` - Login page
- `GET /register` - Registration page
- `POST /login` - Process login
- `POST /register` - Process registration
- `GET /logout` - Logout user

### API Endpoints
- `GET /api/health-news` - Fetch health news
- `POST /api/calculate-bmi` - Calculate BMI
- `POST /api/calculate-bmr` - Calculate BMR
- `POST /api/calculate-calories` - Calculate daily calories
- `POST /api/calculate-bodyfat` - Calculate body fat percentage
- `POST /api/diet-plan` - Generate AI diet plan
- `POST /api/contact` - Submit contact form

### Protected Routes (Login Required)
- `GET /patient/dashboard` - Patient dashboard (patient role only)
- `GET /doctor/dashboard` - Doctor dashboard (doctor role only)
- `GET /admin/dashboard` - Admin dashboard (admin role only)
- `POST /api/appointment/book` - Book appointment (patient only)
- `POST /api/appointment/update/<id>` - Update appointment status (doctor only)
- `POST /api/patient-record/add` - Add patient record (doctor only)
- `POST /api/user/delete/<id>` - Delete user (admin only)
- `GET /prescriptions/<filename>` - Download prescription files (authenticated users)

## Running the Application
The Flask app runs on port 5000 and is accessible via the Replit webview.

## Recent Changes (November 3, 2025)
- **Implemented complete authentication system**:
  - User registration with email validation and password strength requirements
  - Secure login with bcrypt password hashing
  - Role-based access control (admin, doctor, patient)
  - Flask-Login session management
  
- **Built Patient Dashboard**:
  - View health records with prescription downloads
  - Book appointments with doctors
  - Track appointment status
  - Statistics overview
  
- **Built Doctor Dashboard**:
  - Patient management system
  - Add health records with file upload
  - Appointment approval/rejection workflow
  - Patient contact information
  
- **Built Admin Dashboard**:
  - User management (view all users, delete users)
  - System statistics (total users, doctors, patients, appointments)
  - Recent appointments overview
  
- **Added prescription file upload system**:
  - Secure file validation (PDF, JPG, PNG only)
  - 5MB file size limit
  - Automatic filename sanitization
  - Prescription download functionality

- **Updated navbar**:
  - Conditional Login/Register buttons for guests
  - User dropdown menu with name and dashboard link
  - Role-based dashboard routing
  - Flash message system for feedback

- **Database enhancements**:
  - Created users, patients, doctors, patient_records, appointments tables
  - Foreign key relationships
  - Proper indexing and constraints
  
- **Security measures**:
  - Password hashing with Flask-Bcrypt
  - Role-based route protection decorators
  - File upload validation
  - SQL injection prevention through parameterized queries
  - XSS protection through Flask templating

## Future Enhancements
- Email notifications for appointments
- Advanced search and filtering
- Patient medical history charts
- Video consultation integration
- Export health records as PDF
- Multi-language support
- Mobile app version
