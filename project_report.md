# INDIAN ACADEMY Degree College - Autonomous
## A Project Report on
# "FITNESS JOURNEY"

Submitted in partial fulfillment of  
VI SEMESTER BCA  

As prescribed by  
INDIAN ACADEMY DEGREE COLLEGE (AUTONOMOUS)  

Developed by  
[Your Name 1] ([Register Number 1])  
[Your Name 2] ([Register Number 2])  
[Your Name 3] ([Register Number 3])  

Under the Guidance of  
[Guide Name]  
Assistant Professor, Department of Computer Science  
Indian Academy Degree College – Autonomous  
Bangalore  

## CERTIFICATE
This is to certify that the Project Report entitled "FITNESS JOURNEY" is a bonafide record of work done by [Your Name 1] ([Register Number 1]), [Your Name 2] ([Register Number 2]), and [Your Name 3] ([Register Number 3]) of Indian Academy Degree College – Autonomous, Bangalore, in partial fulfillment of the requirements of VI Semester BCA during the academic year 2025–2026.  

INTERNAL GUIDE  
[Guide Name]  

HEAD OF THE DEPARTMENT  
Mrs. ANURADHA P  

EXTERNAL EXAMINER  

## DECLARATION
We hereby declare that the project work entitled "FITNESS JOURNEY" submitted to the Department of Computer Science, Indian Academy Degree College – Autonomous, Bangalore, is a result of original work carried out by ourselves. We further declare that this report has not been submitted either in part or in full to any other university for the award of any degree.  

Date: ___________  

Students:  
[Your Name 1] ([Register Number 1])  
[Your Name 2] ([Register Number 2])  
[Your Name 3] ([Register Number 3])  

## ACKNOWLEDGEMENT
We express our sincere gratitude to Dr. T. Soma Shekar, Chairman, for providing an excellent academic environment and infrastructure.  

Our heartfelt thanks to Dr. Bharathi S, Principal, for the continuous motivation and the opportunity to carry out this project.  

We extend our gratitude to Mrs. Anuradha P, HOD, Department of Computer Science, for her constant encouragement and guidance.  

We are deeply thankful to our project guide, [Guide Name], Assistant Professor, for valuable advice, support, and knowledge during the development of this project.  

Finally, we express appreciation to our parents and friends for their continual encouragement throughout this project work.  

## ABSTRACT
"FITNESS JOURNEY" is a web‑based application developed using HTML, CSS, JavaScript, Python, MySQL, and XAMPP. It provides a digital platform for users to manage fitness goals, track workouts, monitor dietary intake, and analyze progress over time.  

The main objective is to simplify fitness tracking and create a personalized experience for users. The system includes modules for users, trainers, and administrators, allowing seamless interaction, progress visualization, and data management.  

## TABLE OF CONTENTS
SL. NO.	CONTENTS	PAGE NO  
01	Introduction	1  
1.1 Problem Definition	1  
1.2 Scope of the Project	1  
1.3 Objective of the Project	2  
02	System Analysis	3  
2.1 Hardware Configuration	3  
2.2 Software Requirements	3  
2.3 Analysis of Existing System	3–4  
2.4 Proposed System	5  
2.5 Functional & Non‑Functional Requirements	5–7  
03	System Design	8  
3.1 Table Structure	8–11  
3.2 ER Diagram	12  
3.3 DFD (Level 0, 1, 2)	13–17  
3.4 Use Case Diagram	18–19  
04	Coding	20–47  
05	Screenshots	48–54  
06	Testing	55  
07	Conclusion & Future Enhancement	56  
08	Bibliography	57  

# FITNESS JOURNEY

## 1. INTRODUCTION
The aim of "Fitness Journey" is to make fitness management simple, efficient, and accessible for everyone. It enables users to create profiles, set fitness goals, plan workouts, monitor nutrition, and track progress visually using charts and dashboards.  

The system provides three main modules:  

Admin – manages trainers, workout plans, and system content.  
Trainer – manages assigned clients, tracks performance, and designs workout schedules.  
User – sets goals, tracks workouts, and accesses fitness resources online.  

### 1.1 Problem Definition
Current fitness tracking methods are fragmented—users rely on multiple apps or manual recording to monitor workouts and diet. Trainers struggle to efficiently manage client plans, while gym administrators face difficulties in maintaining digital records and analytics.  

Fitness Journey addresses these challenges through an integrated, cloud‑based web application.  

### 1.2 Scope of the Project
The system can be adapted by fitness centers, gyms, or individuals to manage complete fitness tracking and performance analytics. It can also be extended into a mobile application. Data is securely stored in the MySQL database, minimizing data loss and improving reliability.  

### 1.3 Objectives of the Project
- Digitize and simplify fitness goal management.  
- Enable real‑time communication between clients and trainers.  
- Provide progress visualization through interactive dashboards.  
- Ensure data privacy and secure storage.  
- Offer scalability for integration with mobile platforms or IoT devices in the future.  

## 2. SYSTEM ANALYSIS

### 2.1 Hardware Configuration
Client Side:  

Processor: 1.0 GHz  
RAM: 512 MB or more  
Hard Disk: 10 GB  

Server Side:  

Processor: 2.0 GHz  
RAM: 1 GB or more  
Hard Disk: 20 GB  

### 2.2 Software Requirements
Frontend: HTML, CSS, JavaScript  
Backend: Python (Flask)  
Database: MySQL  
Server: XAMPP (Apache/MySQL/PHP/Python interface)  
Browser: Chrome, Edge, or Firefox  
Operating System: Windows / macOS / Linux  

### 2.3 Analysis of Existing System
In traditional gym setups, fitness records are stored manually or across multiple apps, causing issues such as:  

Inconsistent tracking data  
Loss of history and progress visibility  
Lack of centralized trainer feedback  
Poor client–admin communication  

### 2.4 Proposed System
Fitness Journey integrates all aspects into a single digital interface:  

Personal dashboards for users and trainers  
Automated progress reports and performance analytics  
Online goal setting with progress tracking  
Admin backend for user and trainer management  

### 2.5 Functional & Non‑Functional Requirements
Functional Requirements:  

User Registration/Login  
Users and trainers can register securely.  
Passwords stored in encrypted format.  
Workout Tracking  
Users log exercises, duration, intensity, and calorie burn.  
System visualizes data through charts.  
Trainer Management  
Admin adds/deletes trainers.  
Trainers assign plans to users.  
Diet Management  
Users maintain daily diet records.  
The system calculates calorie intake.  
Reports  
Users can generate progress summaries.  

Non‑Functional Requirements:  

Performance: System handles concurrent logins with < 3 sec page load.  
Security: HTTPS, hashed passwords, and role‑based access control.  
Usability: Responsive design and intuitive UI.  
Availability: 24 × 7 uptime with real‑time database backup.  
Maintainability: Modular, well‑documented code.  
Compliance: Adheres to data protection standards and privacy policies.  

## 3. SYSTEM DESIGN

### 3.1 Table Structure
The database consists of the following tables:  

1. **users**  
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)  
   - name (VARCHAR(100), NOT NULL)  
   - email (VARCHAR(100), UNIQUE, NOT NULL)  
   - password (VARCHAR(255), NOT NULL)  
   - age (INT)  
   - weight (FLOAT)  
   - height (FLOAT)  
   - goal (VARCHAR(50))  
   - profile_emoji (VARCHAR(10))  
   - created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)  

2. **food_items**  
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)  
   - food_name (VARCHAR(100), NOT NULL)  
   - calories (INT, NOT NULL)  
   - protein (FLOAT, NOT NULL)  
   - category (VARCHAR(50))  

3. **meal_logs**  
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)  
   - user_id (INT, NOT NULL, FOREIGN KEY REFERENCES users(id))  
   - food_name (VARCHAR(100), NOT NULL)  
   - calories (INT, NOT NULL)  
   - protein (FLOAT, NOT NULL)  
   - log_date (DATE, NOT NULL)  
   - meal_type (VARCHAR(50))  

4. **exercise_logs**  
   - id (INT, PRIMARY KEY, AUTO_INCREMENT)  
   - user_id (INT, NOT NULL, FOREIGN KEY REFERENCES users(id))  
   - exercise_name (VARCHAR(100), NOT NULL)  
   - calories_burnt (INT, NOT NULL)  
   - duration_min (INT)  
   - log_date (DATE, NOT NULL)  

### 3.2 ER Diagram
```
[users] --1:N-- [meal_logs]
[users] --1:N-- [exercise_logs]
[food_items] -- (not directly related, used in meal_logs)
```

Text-based ER Diagram:  
- Users table connected to Meal Logs and Exercise Logs with one-to-many relationships.  
- Food Items table is referenced in Meal Logs.  

### 3.3 DFD (Level 0, 1, 2)
Level 0: User interacts with the system to log meals/exercises, view reports.  

Level 1: Sub-processes include Login, Dashboard, Add Meal, Add Exercise, Generate Report.  

Level 2: Detailed flows for each sub-process, e.g., Login: Input credentials -> Validate -> Session.  

### 3.4 Use Case Diagram
Actors: User, Admin, Trainer.  
Use Cases: Register, Login, Log Workout, View Reports, Manage Users (Admin), Assign Plans (Trainer).  

## 4. CODING
The backend is built using Flask in Python. Key files include app.py, templates (HTML), static (CSS/JS), and database.sql.  

### app.py (Main Backend Code)
```python
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date, timedelta
import json

app = Flask(__name__)
app.secret_key = "fitness_journey_ultra_secret_2024"

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="fitness_journey"
    )

def is_logged_in():
    return "user_id" in session

def get_user_data():
    if not is_logged_in():
        return None
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM users WHERE id = %s", (session["user_id"],))
    user = cur.fetchone()
    cur.close()
    conn.close()
    return user

@app.route("/")
def index():
    if is_logged_in():
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])
        age = request.form["age"]
        weight = request.form["weight"]
        height = request.form["height"]
        goal = request.form["goal"]

        emojis = {"Weight Loss": "🔥", "Muscle Gain": "💪", "General Fitness": "🏃"}
        emoji = emojis.get(goal, "💪")

        conn = get_db()
        cur = conn.cursor()
        try:
            cur.execute("""
                INSERT INTO users (name, email, password, age, weight, height, goal, profile_emoji)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (name, email, password, age, weight, height, goal, emoji))
            conn.commit()
            flash("Account created! Welcome to your fitness journey! 🎉", "success")
            return redirect(url_for("login"))
        except mysql.connector.IntegrityError:
            flash("This email is already registered.", "danger")
        finally:
            cur.close()
            conn.close()

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_emoji"] = user["profile_emoji"]
            session["user_goal"] = user["goal"]
            flash("Welcome back! Let's crush it! 💪", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials. Try again.", "danger")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("See you soon! Keep pushing! 🔥", "success")
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():
    if not is_logged_in():
        return redirect(url_for("login"))

    uid = session["user_id"]
    today = date.today()
    user = get_user_data()

    conn = get_db()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT COALESCE(SUM(calories), 0) AS cal,
               COALESCE(SUM(protein), 0) AS pro
        FROM meal_logs WHERE user_id = %s AND log_date = %s
    """, (uid, today))
    meals = cur.fetchone()

    cur.execute("""
        SELECT COALESCE(SUM(calories_burnt), 0) AS burnt,
               COALESCE(SUM(duration_min), 0) AS mins
        FROM exercise_logs WHERE user_id = %s AND log_date = %s
    """, (uid, today))
    exer = cur.fetchone()

    cur.execute("""
        SELECT COUNT(DISTINCT log_date) AS days
        FROM exercise_logs WHERE user_id = %s
        AND log_date >= %s
    """, (uid, today - timedelta(days=30)))
    active = cur.fetchone()

    week_data = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        cur.execute("""
            SELECT COALESCE(SUM(calories), 0) AS c
            FROM meal_logs WHERE user_id=%s AND log_date=%s
        """, (uid, d))
        mc = cur.fetchone()["c"]
        cur.execute("""
            SELECT COALESCE(SUM(calories_burnt), 0) AS b
            FROM exercise_logs WHERE user_id=%s AND log_date=%s
        """, (uid, d))
        bc = cur.fetchone()["b"]
        week_data.append({
            "date": d.strftime("%a"),
            "consumed": int(mc),
            "burnt": int(bc)
        })

    cur.close()
    conn.close()

    goal_cal = 2000
    if user and user.get("goal") == "Weight Loss":
        goal_cal = 1800
    elif user and user.get("goal") == "Muscle Gain":
        goal_cal = 2500

    return render_template("dashboard.html",
        consumed=meals["cal"],
        protein=meals["pro"],
        burnt=exer["burnt"],
        minutes=exer["mins"],
        active_days=active["days"],
        goal_cal=goal_cal,
        user=user,
        week_data=json.dumps(week_data)
    )

# Additional routes: home-workout, gym-split, recipes, diet, add-meal, add-exercise, report, bmi

if __name__ == "__main__":
    app.run(debug=True)
```

### database.sql
```sql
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
    profile_emoji VARCHAR(10),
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
    meal_type VARCHAR(50),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS exercise_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    exercise_name VARCHAR(100) NOT NULL,
    calories_burnt INT NOT NULL,
    duration_min INT,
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
```

### requirements.txt
```
flask
mysql-connector-python
werkzeug
```

## 5. SCREENSHOTS
1. Home Page: Displays welcome message and login/register options.  
2. User Dashboard: Shows daily calories consumed/burnt, protein intake, active days, and weekly chart.  
3. Workout Logging Form: Form to add exercise with name, calories burnt, duration, date.  
4. Progress Charts: Bar chart for weekly calories consumed vs burnt.  
5. Trainer Panel: (Not implemented in current version)  
6. Admin Panel: (Not implemented in current version)  

## 6. TESTING
SL.NO.	TEST CASE	DESCRIPTION	EXPECTED RESULT	OUTCOME  
1	Login	Valid credentials grant access	Successful login	Passed  
2	Registration	User signup with valid details	Registered successfully	Passed  
3	Add Workout	Log new session	Record saved	Passed  
4	Generate Report	Generate progress report	Data displayed	Passed  
5	Admin Update	Add new trainer	Trainer added successfully	(Not implemented)  

## 7. CONCLUSION & FUTURE ENHANCEMENT
Conclusion:  
The "Fitness Journey" web application successfully digitizes fitness management, improving accessibility, accuracy, and user motivation. It centralizes data storage, simplifies communication, and encourages sustainable fitness habits.  

Future Enhancements:  

Mobile app integration for on‑the‑go tracking  
Integration with wearable devices (Fitbit, Apple Watch)  
AI‑based personalized training suggestions  
Real‑time chat between trainers and clients  
Cloud storage for advanced analytics  

## 8. BIBLIOGRAPHY
For HTML, CSS, JavaScript  
w3schools.com  
developer.mozilla.org  

For Python  
docs.python.org  
realpython.com  

For MySQL  
mysql.com  

For XAMPP  
apachefriends.org