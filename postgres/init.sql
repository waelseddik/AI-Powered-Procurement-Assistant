-- Initialization script for Penny PostgreSQL Database
-- This script runs automatically when the container is first created

-- Create the main database (already created by ENV vars, but keeping for reference)
-- CREATE DATABASE penny_db;

-- Connect to the database
\c penny_db;

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    email VARCHAR(255) PRIMARY KEY,
    username VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create threads table
CREATE TABLE IF NOT EXISTS threads (
    thread_id VARCHAR(255) PRIMARY KEY,
    user_email VARCHAR(255) NOT NULL,
    first_message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_favorite BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (user_email) REFERENCES users(email) ON DELETE CASCADE
);

-- Create index on user_email for faster queries
CREATE INDEX IF NOT EXISTS idx_threads_user_email ON threads(user_email);
CREATE INDEX IF NOT EXISTS idx_threads_updated_at ON threads(updated_at DESC);

-- Note: LangGraph checkpoint tables are NOT created here
-- They will be automatically created by AsyncPostgresSaver on first use

-- Insert default user
INSERT INTO users (email, username) 
VALUES ('default@user.com', 'Default User')
ON CONFLICT (email) DO NOTHING;

-- Grant permissions
GRANT ALL PRIVILEGES ON DATABASE penny_db TO penny_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO penny_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO penny_user;

-- Success message
SELECT 'Database initialized successfully!' AS message;
