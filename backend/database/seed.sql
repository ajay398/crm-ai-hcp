USE crm_ai_hcp;

INSERT INTO users
(
    first_name,
    last_name,
    email,
    password_hash,
    role
)
VALUES
(
    'Admin',
    'User',
    'admin@crm.com',
    '$2b$12$ExampleHashedPassword',
    'ADMIN'
);

INSERT INTO hcps
(
    doctor_name,
    specialty,
    hospital,
    city,
    state,
    phone,
    email
)
VALUES
(
    'Dr. Rahul Sharma',
    'Cardiologist',
    'Apollo Hospital',
    'Delhi',
    'Delhi',
    '9876543210',
    'rahul.sharma@example.com'
);

INSERT INTO products
(
    product_name,
    category,
    description
)
VALUES
(
    'CardioPlus',
    'Cardiology',
    'Supports cardiovascular care.'
);