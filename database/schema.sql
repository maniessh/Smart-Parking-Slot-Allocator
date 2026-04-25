CREATE DATABASE parking_db;
USE parking_db;
CREATE TABLE slots (
    id INT AUTO_INCREMENT PRIMARY KEY,
    slot_number VARCHAR(10),
    status ENUM('free', 'occupied') DEFAULT 'free',
    type ENUM('normal', 'reserved') DEFAULT 'normal',
    distance INT
);
CREATE TABLE vehicles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_number VARCHAR(20),
    user_type ENUM('student', 'staff', 'emergency'),
    slot_id INT,
    entry_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (slot_id) REFERENCES slots(id)
);