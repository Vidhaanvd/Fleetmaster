# Vendor Cab System Walkthrough

## 1. Introduction
We have built a robust **Vendor Cab and Driver Onboarding System** using Python (Django). This system addresses the complex requirements of multi-level vendor hierarchy, role-based access control, and fleet management.

## 2. Architecture
- **Backend**: Django 5.2 (Python) - Chosen for its robust OOP design, built-in authentication, and admin capabilities.
- **Frontend**: Django Templates + Vanilla CSS - Ensuring a lightweight, fast, and responsive UI without heavy JS frameworks.
- **Database**: SQLite (Development) - Easy to set up and portable.
- **Authentication**: Django Auth System - Secure and reliable.

## 3. How to Run
The system is currently running on `http://localhost:8001`.

To restart it manually:
```bash
source venv/bin/activate
python3 manage.py runserver 0.0.0.0:8001
```

## 4. Key Features & Usage

### A. Authentication
- Navigate to `/login/`.
- Login with your credentials.
- **Demo Credentials**: `admin` / `adminpassword` (Superuser).

### B. Dashboard
- Upon login, you are greeted with a **Centralized Dashboard**.
- It shows real-time statistics: Total Vehicles, Active Drivers, Pending Documents.
- This fulfills the "System Monitoring" requirement.

### C. Vendor Hierarchy & Management
- **Super Vendor** (Admin) has full access via `/admin/`.
- **Sub-Vendors** can manage their specific fleet via the main interface.
- **Vehicles**: View, Add, and Monitor status.
- **Drivers**: Manage driver profiles and assignments.

### D. Document Verification
- Upload documents (DL, RC, etc.) for drivers and vehicles.
- Admin/Super Vendor can verify them in the admin panel.

## 5. Design & Trade-offs
- **OOP**: We used Django Models (`Vendor`, `Vehicle`, `Driver`) which are Python classes, utilizing inheritance and encapsulation.
- **Complexity**:
  - **Time**: Optimized database queries using Django ORM's lazy loading and filtering.
  - **Space**: Minimal overhead; media files stored on disk.
- **Fault Tolerance**: Stateless application design allows for easy recovery and scaling.

## 6. Screenshots
We have captured screenshots of the:
1. **Login Page**: Secure entry point.
2. **Dashboard**: Operational overview.
