# Hotel Management System

A GUI-based Hotel Management System developed using Python, Tkinter, and MySQL.  
The project provides efficient hotel operations management including customer handling, room booking, staff management, and payment tracking through a user-friendly desktop interface.

---

# Project Overview

The Hotel Management System is designed to automate and simplify hotel administration tasks.  
It enables hotel staff and administrators to manage customers, room availability, bookings, staff records, and payment transactions efficiently.

The system supports:

- Customer Management
- Room Allocation & Booking
- Payment Tracking
- Staff Management
- Role-Based Access Control
- Database Integration with MySQL
- Interactive GUI Interface

---

# Project Objectives

- To reduce manual hotel record management.
- To provide an easy-to-use graphical interface.
- To maintain room booking and customer records efficiently.
- To implement secure role-based access for Admin and Reception users.
- To demonstrate integration between Python GUI applications and relational databases.
- To practice CRUD operations using MySQL.

---

# Project Requirements

## Software Requirements

| Component | Requirement |
|---|---|
| Programming Language | Python 3.x |
| Database | MySQL |
| GUI Framework | Tkinter |
| Database Connector | PyMySQL |
| IDE | VS Code / PyCharm |
| Operating System | Windows / Linux |

---

## Python Libraries Required

Install dependencies using:

```bash
pip install pymysql
```

---

# Tools & Technologies Used

| Tool / Technology | Purpose |
|---|---|
| Python | Backend Logic |
| Tkinter | GUI Development |
| MySQL | Database Management |
| PyMySQL | Database Connectivity |
| Git | Version Control |
| GitHub | Repository Hosting |

---

# System Architecture

```mermaid
flowchart TD

A[User] --> B[Python Tkinter GUI]

B --> C[Application Logic]

C --> D[(MySQL Database)]

D --> E[Customer Table]
D --> F[Room Table]
D --> G[Booking Table]
D --> H[Payment Table]
D --> I[Staff Table]
```

---

# Data Architecture

```mermaid
erDiagram

CUSTOMER {
    int id PK
    string name
    string phone
    int room_id
}

ROOM {
    int room_id PK
    string type
    int price
    string status
}

BOOKING {
    int booking_id PK
    int customer_id FK
    int room_id FK
}

PAYMENT {
    int payment_id PK
    int booking_id FK
    int amount
}

STAFF {
    int staff_id PK
    string name
    string role
    int salary
}

CUSTOMER ||--o{ BOOKING : books
ROOM ||--o{ BOOKING : assigned_to
BOOKING ||--|| PAYMENT : generates
```

---

# Functional Modules

## 1. Login Module
- Admin Login
- Reception Login
- Role-based interface rendering

---

## 2. Customer Management
- Add Customer
- Delete Customer
- View Customer Records

---

## 3. Room Management
- Add Rooms
- Update Room Status
- Delete Rooms
- View Room Availability

---

## 4. Booking Management
- Book Rooms
- Validate Availability
- Update Room Status Automatically

---

## 5. Payment Management
- Generate Payments
- Display Payment History
- Calculate Total Revenue

---

## 6. Staff Management
- Add Staff
- Update Staff Details
- Delete Staff
- View Staff Records

---

# Repository Structure

```text
Hotel-Management-System/
│
├── database/
│   └── schema.sql
│
├── screenshots/
│   ├── dashboard.png
│   ├── customer.png
│   ├── rooms.png
│   └── payments.png
│
├── src/
│   └── hotel_management.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Project Workflow

```mermaid
sequenceDiagram

participant User
participant GUI
participant Backend
participant Database

User->>GUI: Perform Action
GUI->>Backend: Process Request
Backend->>Database: Execute Query
Database-->>Backend: Return Result
Backend-->>GUI: Update Interface
GUI-->>User: Display Output
```

---

# Database Design Features

- Relational Database Structure
- Foreign Key Constraints
- Auto Increment Primary Keys
- Cascading Deletes
- Normalized Tables
- Transaction Management

---

# Key Features

- Interactive Desktop GUI
- Real-Time Database Connectivity
- Room Availability Tracking
- Secure CRUD Operations
- Structured Database Design
- Admin & Reception Access Control

---

# Future Enhancements

- Authentication with Password Encryption
- Billing Invoice Generation
- Email Notifications
- Online Room Reservation
- Analytics Dashboard
- Cloud Database Deployment

---

# Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/your-username/Hotel-Management-System.git
```

---

## 2. Navigate to Project Folder

```bash
cd Hotel-Management-System
```

---

## 3. Install Dependencies

```bash
pip install pymysql
```

---

## 4. Configure Database

Import the SQL file:

```sql
SOURCE database/schema.sql;
```

---

## 5. Run the Application

```bash
python hotel_management.py
```

---
