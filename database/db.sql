-- CREATE DATABASE slot_booking;

-- USE slot_booking;

-- CREATE TABLE slots (
--     id INT AUTO_INCREMENT PRIMARY KEY,
--     slot_time VARCHAR(50),
--     slot_date DATE,
--     is_booked BOOLEAN DEFAULT FALSE
-- );

-- CREATE TABLE bookings (
--     id INT AUTO_INCREMENT PRIMARY KEY,
--     name VARCHAR(100),
--     email VARCHAR(100),
--     slot_id INT UNIQUE,
--     FOREIGN KEY (slot_id) REFERENCES slots(id)
-- );




-- INSERT INTO slots (slot_time, slot_date) VALUES
-- ('10:00 AM - 11:00 AM', '2026-03-22'),
-- ('11:00 AM - 12:00 PM', '2026-03-22'),
-- ('12:00 PM - 01:00 PM', '2026-03-22'),
-- ('02:00 PM - 03:00 PM', '2026-03-22'),
-- ('03:00 PM - 04:00 PM', '2026-03-22');


CREATE DATABASE slot_booking;

USE slot_booking;

CREATE TABLE slots (
    id INT AUTO_INCREMENT PRIMARY KEY,
    slot_time VARCHAR(50),
    slot_date DATE,
    is_booked BOOLEAN DEFAULT FALSE
);

CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    slot_id INT UNIQUE,
    FOREIGN KEY (slot_id) REFERENCES slots(id)
);