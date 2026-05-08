CREATE DATABASE IF NOT EXISTS fitness_journey;
USE fitness_journey;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    age INT,
    weight FLOAT,
    height FLOAT,
    goal VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS food_items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    food_name VARCHAR(100) NOT NULL,
    calories INT NOT NULL,
    protein FLOAT NOT NULL,
    category VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS meal_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    food_name VARCHAR(100) NOT NULL,
    calories INT NOT NULL,
    protein FLOAT NOT NULL,
    log_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS exercise_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    exercise_name VARCHAR(100) NOT NULL,
    calories_burnt INT NOT NULL,
    log_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

INSERT INTO food_items (food_name, calories, protein, category) VALUES
('Boiled Egg', 78, 6, 'Protein'),
('Chicken Breast 100g', 165, 31, 'Protein'),
('Paneer 100g', 265, 18, 'Protein'),
('Oats 50g', 190, 6, 'Carbs'),
('Brown Rice 100g', 112, 2.6, 'Carbs'),
('Banana', 105, 1.3, 'Fruit'),
('Apple', 95, 0.5, 'Fruit'),
('Greek Yogurt', 100, 10, 'Protein'),
('Peanut Butter 1 tbsp', 94, 4, 'Fats'),
('Milk 250ml', 150, 8, 'Protein'),
('Dal 1 bowl', 180, 9, 'Protein'),
('Chapati', 120, 3, 'Carbs'),
('Sprouts 100g', 100, 8, 'Protein'),
('Tuna 100g', 132, 28, 'Protein'),
('Sweet Potato 100g', 86, 1.6, 'Carbs');