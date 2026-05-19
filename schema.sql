-- Create Database
CREATE DATABASE IF NOT EXISTS hotel_db;

USE hotel_db;

-- ---------------- CUSTOMER ----------------
CREATE TABLE Customer (
    id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    room_id INT NULL
);

-- ---------------- ROOM ----------------
CREATE TABLE Room (
    room_id INT PRIMARY KEY,
    type VARCHAR(50),
    price INT,
    status VARCHAR(20) DEFAULT 'Available'
);

-- ---------------- BOOKING ----------------
CREATE TABLE Booking (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    room_id INT,

    FOREIGN KEY (customer_id)
        REFERENCES Customer(id)
        ON DELETE CASCADE,

    FOREIGN KEY (room_id)
        REFERENCES Room(room_id)
        ON DELETE CASCADE
);

-- ---------------- PAYMENT ----------------
CREATE TABLE Payment (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id INT,
    amount INT,

    FOREIGN KEY (booking_id)
        REFERENCES Booking(booking_id)
        ON DELETE CASCADE
);

-- ---------------- STAFF ----------------
CREATE TABLE Staff (
    staff_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    role VARCHAR(50),
    salary INT
);

-- ---------------- SAMPLE DATA ----------------

INSERT INTO Room VALUES
(101, 'Single', 1500, 'Available'),
(102, 'Double', 2500, 'Available'),
(103, 'Deluxe', 4000, 'Available');

INSERT INTO Staff(name, role, salary) VALUES
('Rahul', 'Manager', 50000),
('Aman', 'Receptionist', 25000);

INSERT INTO Customer VALUES
(1, 'Rohan', '9876543210', NULL),
(2, 'Priya', '9123456780', NULL);