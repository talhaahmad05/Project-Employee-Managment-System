-- Create database if not exists (Uncomment if needed)
-- CREATE DATABASE ems_db;
-- GO
-- USE ems_db;
-- GO

-- Create users table
CREATE TABLE users (
    id INT IDENTITY(1,1) PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('Admin', 'HR'))
);

-- Create departments table
CREATE TABLE departments (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT
);

-- Create employees table
CREATE TABLE employees (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    cnic VARCHAR(20) UNIQUE NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100) UNIQUE,
    department_id INT FOREIGN KEY REFERENCES departments(id) ON DELETE SET NULL,
    designation VARCHAR(100),
    joining_date DATE,
    salary_base DECIMAL(18, 2)
);

-- Create attendance table
CREATE TABLE attendance (
    id INT IDENTITY(1,1) PRIMARY KEY,
    employee_id INT FOREIGN KEY REFERENCES employees(id) ON DELETE CASCADE,
    date DATE NOT NULL,
    status VARCHAR(10) NOT NULL CHECK (status IN ('Present', 'Absent', 'Late')),
    UNIQUE (employee_id, date)
);

-- Create leaves table
CREATE TABLE leaves (
    id INT IDENTITY(1,1) PRIMARY KEY,
    employee_id INT FOREIGN KEY REFERENCES employees(id) ON DELETE CASCADE,
    from_date DATE NOT NULL,
    to_date DATE NOT NULL,
    reason TEXT,
    status VARCHAR(20) DEFAULT 'Pending' CHECK (status IN ('Pending', 'Approved', 'Rejected'))
);

-- Create payroll table
CREATE TABLE payroll (
    id INT IDENTITY(1,1) PRIMARY KEY,
    employee_id INT FOREIGN KEY REFERENCES employees(id) ON DELETE CASCADE,
    month INT NOT NULL CHECK (month BETWEEN 1 AND 12),
    year INT NOT NULL,
    base_salary DECIMAL(18, 2) NOT NULL,
    deductions DECIMAL(18, 2) DEFAULT 0,
    net_salary DECIMAL(18, 2) NOT NULL,
    UNIQUE (employee_id, month, year)
);

-- Create performance table
CREATE TABLE performance (
    id INT IDENTITY(1,1) PRIMARY KEY,
    employee_id INT FOREIGN KEY REFERENCES employees(id) ON DELETE CASCADE,
    period VARCHAR(50) NOT NULL,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    comments TEXT
);

-- Insert default admin user (password is 'admin123' in plain text for testing, normally you'd hash this)
-- Here we store plain text just for simplicity unless we're hashing it in Python
INSERT INTO users (username, password_hash, role) VALUES ('admin', 'admin123', 'Admin');
