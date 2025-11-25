# Vendor Cab and Driver Onboarding System

## Overview
This is a comprehensive Vendor Cab and Driver Onboarding System built with Python and Django. It supports multi-level vendor hierarchy, role-based access control, and efficient fleet management.

## Features
- **Multi-Level Vendor Hierarchy**: Super Vendor -> Regional Vendor -> City Vendor -> Local Vendor.
- **Role-Based Access Control (RBAC)**: Vendors can only manage their own fleet and sub-vendors.
- **Authentication**: Robust user authentication using Django's built-in system.
- **Dashboard**: Centralized dashboard for monitoring fleet status.
- **Document Management**: Upload and verification of driver/vehicle documents.

## Setup Instructions
1. **Prerequisites**: Python 3.8+
2. **Install Dependencies**:
   ```bash
   pip install django
   ```
3. **Run Migrations**:
   ```bash
   python3 manage.py migrate
   ```
4. **Create Superuser**:
   ```bash
   python3 manage.py createsuperuser
   ```
5. **Run Server**:
   ```bash
   python3 manage.py runserver
   ```

## Complexity Analysis

### Time Complexity
- **Hierarchy Traversal**: Fetching all sub-vendors is `O(N)` where N is the number of vendors in the subtree. We use recursive queries or optimized CTEs (if using PostgreSQL) to handle this. In the current implementation, it's `O(N)` recursive calls.
- **Search/Filtering**: Database queries use indexed fields (like `vendor_id`, `registration_number`), ensuring `O(log M)` lookup time where M is the number of records.

### Space Complexity
- **Storage**: Space grows linearly `O(M)` with the number of vehicles, drivers, and documents.
- **Memory**: The application is stateless, so memory usage per request is minimal, scaling with the size of the result set.

## Trade-offs
1. **Framework Choice (Django)**:
   - *Pros*: Rapid development, built-in security (auth, CSRF, SQL injection protection), robust ORM, admin interface.
   - *Cons*: Slightly higher overhead compared to micro-frameworks like Flask/FastAPI.
   - *Decision*: Chosen for its "batteries-included" nature which fits the complex requirements of auth, admin, and ORM well.

2. **Database (SQLite)**:
   - *Pros*: Zero configuration, file-based.
   - *Cons*: Not suitable for high-concurrency write operations.
   - *Decision*: Used for development/demonstration. For production, PostgreSQL is recommended.

3. **Hierarchy Implementation**:
   - *Adjacency List (Parent Pointer)*: Simple to implement but expensive for deep hierarchy queries.
   - *Trade-off*: Accepted for simplicity given the likely depth of the hierarchy (4 levels).

## System Monitoring & Failure Handling
- **Fault Tolerance**: The system is designed to be stateless. If a server fails, a load balancer can redirect traffic to another instance.
- **Data Integrity**: Transactions are used (Django default) to ensure atomicity of operations (e.g., assigning a driver to a vehicle).
- **Error Handling**: Comprehensive error pages and logging are configured.
# Fleetmaster
# Fleetmaster
