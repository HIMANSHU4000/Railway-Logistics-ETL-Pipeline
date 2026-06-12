-- 1. Create the dedicated database for the pipeline
CREATE DATABASE railway_logistics_db;
USE railway_logistics_db;

-- 2. Create the table for static train information
CREATE TABLE trains (
    train_number INT PRIMARY KEY,
    train_name VARCHAR(100),
    source_station_code VARCHAR(10),
    destination_station_code VARCHAR(10)
);

-- 3. Create the time-series table for live delay tracking
CREATE TABLE delay_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    train_number INT,
    tracking_date DATE,
    current_station VARCHAR(50),
    scheduled_arrival TIME,
    actual_arrival TIME,
    delay_minutes INT,
    status VARCHAR(20),
    FOREIGN KEY (train_number) REFERENCES trains(train_number)
);

-- 4. Insert our first target train
INSERT INTO trains (train_number, train_name, source_station_code, destination_station_code) 
VALUES (14680, 'ASR-NDLS Intercity Express', 'ASR', 'NDLS');