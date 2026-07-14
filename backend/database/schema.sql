CREATE DATABASE IF NOT EXISTS crm_ai_hcp
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE crm_ai_hcp;

-- ===================================================
-- USERS
-- ===================================================

CREATE TABLE users (

    id BIGINT AUTO_INCREMENT PRIMARY KEY,

    first_name VARCHAR(100) NOT NULL,

    last_name VARCHAR(100) NOT NULL,

    email VARCHAR(255) NOT NULL UNIQUE,

    password_hash VARCHAR(255) NOT NULL,

    role ENUM(
        'ADMIN',
        'MANAGER',
        'SALES_REP'
    ) NOT NULL DEFAULT 'SALES_REP',

    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP

);

-- ===================================================
-- HCPS
-- ===================================================

CREATE TABLE hcps (

    id BIGINT AUTO_INCREMENT PRIMARY KEY,

    doctor_name VARCHAR(200) NOT NULL,

    specialty VARCHAR(100) NOT NULL,

    hospital VARCHAR(255),

    city VARCHAR(100),

    state VARCHAR(100),

    phone VARCHAR(20),

    email VARCHAR(255),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP

);

-- ===================================================
-- PRODUCTS
-- ===================================================

CREATE TABLE products (

    id BIGINT AUTO_INCREMENT PRIMARY KEY,

    product_name VARCHAR(200) NOT NULL,

    category VARCHAR(100),

    description TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP

);

-- ===================================================
-- INTERACTIONS
-- ===================================================

CREATE TABLE interactions (

    id BIGINT AUTO_INCREMENT PRIMARY KEY,

    user_id BIGINT NOT NULL,

    hcp_id BIGINT NOT NULL,

    interaction_type ENUM(
        'VISIT',
        'CALL',
        'EMAIL',
        'CHAT'
    ) NOT NULL,

    notes TEXT,

    ai_summary TEXT,

    sentiment VARCHAR(50),

    follow_up_date DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_interaction_user
        FOREIGN KEY (user_id)
        REFERENCES users(id),

    CONSTRAINT fk_interaction_hcp
        FOREIGN KEY (hcp_id)
        REFERENCES hcps(id)

);

-- ===================================================
-- INTERACTION PRODUCTS
-- ===================================================

CREATE TABLE interaction_products (

    interaction_id BIGINT NOT NULL,

    product_id BIGINT NOT NULL,

    PRIMARY KEY (
        interaction_id,
        product_id
    ),

    CONSTRAINT fk_ip_interaction
        FOREIGN KEY (interaction_id)
        REFERENCES interactions(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_ip_product
        FOREIGN KEY (product_id)
        REFERENCES products(id)

);


CREATE INDEX idx_user_email
ON users(email);

CREATE INDEX idx_hcp_name
ON hcps(doctor_name);

CREATE INDEX idx_specialty
ON hcps(specialty);

CREATE INDEX idx_product_name
ON products(product_name);

CREATE INDEX idx_interaction_created
ON interactions(created_at);

CREATE INDEX idx_follow_up
ON interactions(follow_up_date);