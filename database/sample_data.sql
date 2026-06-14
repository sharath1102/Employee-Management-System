USE employee_management;

INSERT INTO roles (name, description) VALUES
('Admin', 'Full system access including employee create, update, and delete'),
('User', 'Read-only employee and dashboard access')
ON DUPLICATE KEY UPDATE description = VALUES(description);

-- Password for both users is: Admin@123
-- Hashes are generated with Werkzeug password hashing.
INSERT INTO users (username, email, password_hash, role_id) VALUES
('admin', 'admin@example.com', 'scrypt:32768:8:1$pxe2C4QUrA0SDTkr$fb8507fc6d5c9c25912ecda5062c89becaa775c9929610a983b64d36dcd4b389a3d0bd8291e8f31a2c7b196b7aadec2ec1b71359ee18d2cae784201c653f1780', (SELECT id FROM roles WHERE name = 'Admin')),
('viewer', 'viewer@example.com', 'scrypt:32768:8:1$pxe2C4QUrA0SDTkr$fb8507fc6d5c9c25912ecda5062c89becaa775c9929610a983b64d36dcd4b389a3d0bd8291e8f31a2c7b196b7aadec2ec1b71359ee18d2cae784201c653f1780', (SELECT id FROM roles WHERE name = 'User'))
ON DUPLICATE KEY UPDATE email = VALUES(email);

INSERT INTO employees
(first_name, last_name, email, phone_number, department, designation, date_of_joining, salary, status)
VALUES
('Asha', 'Raman', 'asha.raman@example.com', '+91 98765 10001', 'Engineering', 'Backend Engineer', '2022-04-11', 1450000.00, 'Active'),
('Rahul', 'Mehta', 'rahul.mehta@example.com', '+91 98765 10002', 'Engineering', 'Frontend Engineer', '2021-09-20', 1320000.00, 'Active'),
('Neha', 'Kapoor', 'neha.kapoor@example.com', '+91 98765 10003', 'Human Resources', 'HR Manager', '2020-01-15', 1180000.00, 'Active'),
('Imran', 'Khan', 'imran.khan@example.com', '+91 98765 10004', 'Finance', 'Financial Analyst', '2023-06-05', 980000.00, 'Active'),
('Priya', 'Nair', 'priya.nair@example.com', '+91 98765 10005', 'Product', 'Product Manager', '2019-11-01', 1650000.00, 'Active'),
('Vikram', 'Iyer', 'vikram.iyer@example.com', '+91 98765 10006', 'Operations', 'Operations Lead', '2018-07-23', 1100000.00, 'Inactive')
ON DUPLICATE KEY UPDATE department = VALUES(department), status = VALUES(status);
