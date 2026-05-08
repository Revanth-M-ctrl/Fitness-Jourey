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


@app.route("/home-workout")
def home_workout():
    if not is_logged_in():
        return redirect(url_for("login"))

    workouts = [
        {"title": "HIIT Fat Burning Cardio", "desc": "Intense cardio to maximize calorie burn at home.", "video": "https://www.youtube.com/embed/ml6cT4AZdqI", "dur": "30 min", "level": "Intermediate", "cat": "Cardio", "cal": "300-400"},
        {"title": "Six Pack Abs in 10 Min", "desc": "Get shredded abs with this intense core routine.", "video": "", "dur": "10 min", "level": "Beginner", "cat": "Abs", "cal": "80-120"},
        {"title": "Upper Body Strength", "desc": "Build chest, back, shoulders without any equipment.", "video": "https://www.youtube.com/embed/IODxDxX7oi4", "dur": "25 min", "level": "Intermediate", "cat": "Upper Body", "cal": "200-250"},
        {"title": "Leg Day at Home", "desc": "Build strong legs and glutes without weights.", "video": "https://www.youtube.com/embed/RjexvOAsVtI", "dur": "20 min", "level": "Intermediate", "cat": "Legs", "cal": "180-220"},
        {"title": "Yoga for Flexibility", "desc": "Improve flexibility and reduce stress with yoga.", "video": "https://www.youtube.com/embed/v7AYKMP6rOE", "dur": "30 min", "level": "Beginner", "cat": "Yoga", "cal": "100-150"},
        {"title": "Morning Energy Stretch", "desc": "Start your day with energy and focus.", "video": "https://www.youtube.com/embed/sTANio_2E0Q", "dur": "10 min", "level": "Beginner", "cat": "Stretching", "cal": "50-80"},
        {"title": "Push-Up Masterclass", "desc": "Master 15 different push-up variations.", "video": "https://www.youtube.com/embed/UoC_O3HzsH0", "dur": "15 min", "level": "Intermediate", "cat": "Upper Body", "cal": "120-160"},
        {"title": "Pilates Core Sculpt", "desc": "Strengthen and tone through pilates movements.", "video": "https://www.youtube.com/embed/K56Z12XNQ5c", "dur": "20 min", "level": "Beginner", "cat": "Pilates", "cal": "120-160"},        {"title": "Bedtime Stretch Routine", "desc": "Relax your body before sleep for recovery.", "video": "https://www.youtube.com/embed/sTANio_2E0Q", "dur": "15 min", "level": "Beginner", "cat": "Stretching", "cal": "40-60"}
    ]

    return render_template("home_workout.html", workouts=workouts)


@app.route("/gym-split")
def gym_split():
    if not is_logged_in():
        return redirect(url_for("login"))

    split = {
        "Monday": {
            "title": "Chest & Triceps", "emoji": "🏋️", "color": "#ff3366",
            "focus": "Push Day - Build a bigger chest and stronger triceps",
            "video": "https://www.youtube.com/embed/IODxDxX7oi4",
            "warmup": "5 min jump rope + arm circles",
            "exercises": [
                {"name": "Barbell Bench Press", "sets": "4", "reps": "8-10", "rest": "90s", "muscle": "Chest"},
                {"name": "Incline Dumbbell Press", "sets": "3", "reps": "10-12", "rest": "60s", "muscle": "Upper Chest"},
                {"name": "Cable Chest Fly", "sets": "3", "reps": "12-15", "rest": "60s", "muscle": "Chest"},
                {"name": "Dips (Weighted)", "sets": "3", "reps": "8-10", "rest": "90s", "muscle": "Chest/Triceps"},
                {"name": "Tricep Pushdown", "sets": "4", "reps": "10-12", "rest": "60s", "muscle": "Triceps"},
                {"name": "Skull Crushers", "sets": "3", "reps": "10-12", "rest": "60s", "muscle": "Triceps"},
                {"name": "Diamond Push-ups", "sets": "3", "reps": "To Failure", "rest": "45s", "muscle": "Triceps"}
            ]
        },
        "Tuesday": {
            "title": "Back & Biceps", "emoji": "💪", "color": "#00d4ff",
            "focus": "Pull Day - Develop a wide back and peaked biceps",
            "video": "https://www.youtube.com/embed/eGo4IYlbE5g",
            "warmup": "5 min rowing machine + band pull-aparts",
            "exercises": [
                {"name": "Deadlifts", "sets": "4", "reps": "6-8", "rest": "120s", "muscle": "Back"},
                {"name": "Pull-Ups (Weighted)", "sets": "4", "reps": "8-10", "rest": "90s", "muscle": "Lats"},
                {"name": "Barbell Row", "sets": "3", "reps": "10-12", "rest": "60s", "muscle": "Back"},
                {"name": "Seated Cable Row", "sets": "3", "reps": "10-12", "rest": "60s", "muscle": "Mid Back"},
                {"name": "Face Pulls", "sets": "3", "reps": "15-20", "rest": "45s", "muscle": "Rear Delts"},
                {"name": "Barbell Curl", "sets": "4", "reps": "10-12", "rest": "60s", "muscle": "Biceps"},
                {"name": "Hammer Curl", "sets": "3", "reps": "12-15", "rest": "45s", "muscle": "Biceps"}
            ]
        },
        "Wednesday": {
            "title": "Legs & Glutes", "emoji": "🦵", "color": "#00ff88",
            "focus": "Leg Day - Build powerful legs and strong glutes",
            "video": "",
            "warmup": "5 min cycling + bodyweight squats",
            "exercises": [
                {"name": "Barbell Squats", "sets": "4", "reps": "8-10", "rest": "120s", "muscle": "Quads"},
                {"name": "Romanian Deadlift", "sets": "3", "reps": "10-12", "rest": "90s", "muscle": "Hamstrings"},
                {"name": "Leg Press", "sets": "3", "reps": "10-12", "rest": "60s", "muscle": "Quads"},
                {"name": "Walking Lunges", "sets": "3", "reps": "12 each", "rest": "60s", "muscle": "Quads/Glutes"},
                {"name": "Leg Extensions", "sets": "3", "reps": "12-15", "rest": "45s", "muscle": "Quads"},
                {"name": "Leg Curls", "sets": "3", "reps": "12-15", "rest": "45s", "muscle": "Hamstrings"},
                {"name": "Standing Calf Raises", "sets": "4", "reps": "15-20", "rest": "45s", "muscle": "Calves"}
            ]
        },
        "Thursday": {
            "title": "Shoulders & Abs", "emoji": "🎯", "color": "#ff8c00",
            "focus": "Boulder shoulders and shredded core",
            "video": "https://www.youtube.com/embed/qEwKCR5JCog",
            "warmup": "5 min arm swings + band shoulder rotations",
            "exercises": [
                {"name": "Overhead Press", "sets": "4", "reps": "8-10", "rest": "90s", "muscle": "Shoulders"},
                {"name": "Lateral Raises", "sets": "4", "reps": "12-15", "rest": "45s", "muscle": "Side Delts"},
                {"name": "Front Raises", "sets": "3", "reps": "10-12", "rest": "45s", "muscle": "Front Delts"},
                {"name": "Reverse Fly", "sets": "3", "reps": "12-15", "rest": "45s", "muscle": "Rear Delts"},
                {"name": "Hanging Leg Raises", "sets": "3", "reps": "12-15", "rest": "60s", "muscle": "Lower Abs"},
                {"name": "Cable Crunches", "sets": "3", "reps": "15-20", "rest": "45s", "muscle": "Upper Abs"},
                {"name": "Plank Hold", "sets": "3", "reps": "60 sec", "rest": "30s", "muscle": "Core"}
            ]
        },
        "Friday": {
            "title": "Arms & Forearms", "emoji": "💥", "color": "#a855f7",
            "focus": "Arm day - Bigger biceps, triceps and grip strength",
            "video": "",
            "warmup": "5 min light curls + wrist rotations",
            "exercises": [
                {"name": "Close Grip Bench Press", "sets": "4", "reps": "8-10", "rest": "90s", "muscle": "Triceps"},
                {"name": "Preacher Curl", "sets": "3", "reps": "10-12", "rest": "60s", "muscle": "Biceps"},
                {"name": "Overhead Tricep Extension", "sets": "3", "reps": "12-15", "rest": "60s", "muscle": "Triceps"},
                {"name": "Concentration Curl", "sets": "3", "reps": "10-12", "rest": "45s", "muscle": "Biceps"},
                {"name": "Cable Tricep Kickback", "sets": "3", "reps": "12-15", "rest": "45s", "muscle": "Triceps"},
                {"name": "Wrist Curls", "sets": "3", "reps": "15-20", "rest": "30s", "muscle": "Forearms"},
                {"name": "Reverse Curl", "sets": "3", "reps": "12-15", "rest": "45s", "muscle": "Forearms"}
            ]
        },
        "Saturday": {
            "title": "Cardio & Core", "emoji": "🔥", "color": "#f43f5e",
            "focus": "Burn fat and strengthen your core",
            "video": "https://www.youtube.com/embed/ml6cT4AZdqI",
            "warmup": "5 min light jog + dynamic stretches",
            "exercises": [
                {"name": "Treadmill Intervals", "sets": "1", "reps": "20 min", "rest": "-", "muscle": "Cardio"},
                {"name": "Cycling", "sets": "1", "reps": "15 min", "rest": "-", "muscle": "Cardio"},
                {"name": "Battle Ropes", "sets": "3", "reps": "30 sec", "rest": "30s", "muscle": "Full Body"},
                {"name": "Russian Twists", "sets": "3", "reps": "20 reps", "rest": "30s", "muscle": "Obliques"},
                {"name": "Bicycle Crunches", "sets": "3", "reps": "20 reps", "rest": "30s", "muscle": "Abs"},
                {"name": "Mountain Climbers", "sets": "3", "reps": "30 sec", "rest": "30s", "muscle": "Core"},
                {"name": "Burpees", "sets": "3", "reps": "10 reps", "rest": "60s", "muscle": "Full Body"}
            ]
        },
        "Sunday": {
            "title": "Rest & Recovery", "emoji": "🧘", "color": "#22d3ee",
            "focus": "Active recovery for muscle repair and growth",
            "video": "https://www.youtube.com/embed/v7AYKMP6rOE",
            "warmup": "Deep breathing exercises",
            "exercises": [
                {"name": "Light Walking", "sets": "1", "reps": "30 min", "rest": "-", "muscle": "Recovery"},
                {"name": "Full Body Stretching", "sets": "1", "reps": "20 min", "rest": "-", "muscle": "Flexibility"},
                {"name": "Yoga Flow", "sets": "1", "reps": "20 min", "rest": "-", "muscle": "Mind-Body"},
                {"name": "Foam Rolling", "sets": "1", "reps": "15 min", "rest": "-", "muscle": "Recovery"},
                {"name": "Meditation", "sets": "1", "reps": "10 min", "rest": "-", "muscle": "Mental"},
                {"name": "Cold/Hot Shower", "sets": "1", "reps": "10 min", "rest": "-", "muscle": "Recovery"},
                {"name": "Sleep 8+ Hours", "sets": "1", "reps": "All Night", "rest": "-", "muscle": "Growth"}
            ]
        }
    }

    return render_template("gym_split.html", split=split)


@app.route("/recipes")
def recipes():
    if not is_logged_in():
        return redirect(url_for("login"))

    recipe_list = [
        {"name": "Protein Oatmeal Bowl", "img": "https://images.unsplash.com/photo-1517673400267-0251440c45dc?w=500", "cal": 350, "pro": 25, "cat": "Breakfast", "time": "10 min", "diff": "Easy",
         "ing": ["50g Oats", "1 Scoop Whey Protein", "1 Banana", "1 tbsp Peanut Butter", "200ml Milk", "Honey"],
         "steps": "1. Cook oats in milk for 3 min. 2. Let cool slightly. 3. Mix in protein powder. 4. Top with banana slices and peanut butter. 5. Drizzle honey."},
        {"name": "Grilled Chicken Salad", "img": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=500", "cal": 420, "pro": 40, "cat": "Lunch", "time": "20 min", "diff": "Easy",
         "ing": ["150g Chicken Breast", "Mixed Greens", "Cherry Tomatoes", "Cucumber", "Olive Oil", "Lemon", "Feta Cheese"],
         "steps": "1. Season chicken with salt, pepper, herbs. 2. Grill for 6 min each side. 3. Slice chicken. 4. Toss greens with veggies. 5. Add chicken on top. 6. Drizzle olive oil and lemon."},
        {"name": "Paneer Tikka Wrap", "img": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=500", "cal": 480, "pro": 28, "cat": "Lunch", "time": "25 min", "diff": "Medium",
         "ing": ["100g Paneer", "1 Whole Wheat Wrap", "Onions", "Bell Peppers", "Yogurt", "Tikka Masala", "Mint Chutney"],
         "steps": "1. Cube paneer and marinate in yogurt + spices for 15 min. 2. Grill or pan-fry paneer. 3. Warm the wrap. 4. Add paneer, veggies, chutney. 5. Roll tightly and serve."},
        {"name": "Greek Yogurt Parfait", "img": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=500", "cal": 280, "pro": 20, "cat": "Snack", "time": "5 min", "diff": "Easy",
         "ing": ["200g Greek Yogurt", "Granola", "Mixed Berries", "Honey", "Almonds", "Chia Seeds"],
         "steps": "1. Layer yogurt in a glass. 2. Add granola layer. 3. Add berries. 4. Repeat layers. 5. Top with almonds and chia seeds. 6. Drizzle honey."},
        {"name": "Egg White Omelette", "img": "https://images.unsplash.com/photo-1525351484163-7529414344d8?w=500", "cal": 220, "pro": 24, "cat": "Breakfast", "time": "10 min", "diff": "Easy",
         "ing": ["4 Egg Whites", "1 Whole Egg", "Spinach", "Mushrooms", "Bell Peppers", "Low-fat Cheese"],
         "steps": "1. Whisk egg whites and whole egg. 2. Heat pan with spray oil. 3. Pour eggs. 4. Add veggies on one half. 5. Sprinkle cheese. 6. Fold and serve."},
        {"name": "Quinoa Buddha Bowl", "img": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500", "cal": 450, "pro": 18, "cat": "Dinner", "time": "30 min", "diff": "Medium",
         "ing": ["100g Quinoa", "Chickpeas", "Avocado", "Roasted Sweet Potato", "Kale", "Tahini", "Lemon"],
         "steps": "1. Cook quinoa as per packet. 2. Roast sweet potato and chickpeas. 3. Arrange all in a bowl. 4. Slice avocado on top. 5. Drizzle tahini dressing."},
        {"name": "Baked Salmon", "img": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=500", "cal": 520, "pro": 42, "cat": "Dinner", "time": "25 min", "diff": "Medium",
         "ing": ["200g Salmon Fillet", "Broccoli", "Asparagus", "Olive Oil", "Lemon", "Garlic", "Herbs"],
         "steps": "1. Preheat oven to 200°C. 2. Place salmon on tray. 3. Season with garlic, lemon, herbs. 4. Add veggies around salmon. 5. Bake 18-20 min. 6. Serve hot."},
        {"name": "Protein Smoothie", "img": "https://images.unsplash.com/photo-1502741224143-90386d7f8c82?w=500", "cal": 320, "pro": 30, "cat": "Snack", "time": "5 min", "diff": "Easy",
         "ing": ["1 Scoop Protein Powder", "1 Banana", "Berries", "Almond Milk", "Spinach", "Chia Seeds", "Ice"],
         "steps": "1. Add all ingredients to blender. 2. Blend for 60 seconds until smooth. 3. Pour in glass. 4. Add chia seeds on top. 5. Enjoy immediately."},
        {"name": "Tuna Avocado Sandwich", "img": "https://images.unsplash.com/photo-1481070555726-e2fe8357725c?w=500", "cal": 380, "pro": 32, "cat": "Lunch", "time": "10 min", "diff": "Easy",
         "ing": ["100g Canned Tuna", "Half Avocado", "Whole Grain Bread", "Lettuce", "Tomato", "Lemon"],
         "steps": "1. Drain tuna and place in bowl. 2. Mash avocado and mix with tuna. 3. Add lemon juice. 4. Toast bread. 5. Layer lettuce, tuna mix, tomato. 6. Close sandwich."},
        {"name": "Chicken Stir Fry", "img": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=500", "cal": 440, "pro": 38, "cat": "Dinner", "time": "20 min", "diff": "Easy",
         "ing": ["150g Chicken", "Broccoli", "Bell Peppers", "Soy Sauce", "Garlic", "Ginger", "Brown Rice"],
         "steps": "1. Cook brown rice. 2. Slice chicken and veggies. 3. Stir fry chicken in garlic and ginger. 4. Add veggies and soy sauce. 5. Cook 5 min. 6. Serve over rice."},
        {"name": "Avocado Toast", "img": "https://images.unsplash.com/photo-1541519227354-08fa5d50c44d?w=500", "cal": 340, "pro": 18, "cat": "Breakfast", "time": "10 min", "diff": "Easy",
         "ing": ["2 Slices Whole Grain Bread", "1 Avocado", "2 Eggs", "Salt", "Pepper", "Chili Flakes", "Cherry Tomatoes"],
         "steps": "1. Toast bread until golden. 2. Mash avocado with salt and pepper. 3. Spread on toast. 4. Poach or fry eggs. 5. Place eggs on top. 6. Add chili flakes and tomatoes."},
        {"name": "Sprouts Chaat", "img": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=500", "cal": 200, "pro": 15, "cat": "Snack", "time": "10 min", "diff": "Easy",
         "ing": ["100g Mixed Sprouts", "Onion", "Tomato", "Cucumber", "Lemon", "Chaat Masala", "Coriander"],
         "steps": "1. Boil sprouts for 5 min. 2. Chop onion, tomato, cucumber. 3. Mix everything together. 4. Add lemon juice and chaat masala. 5. Garnish with coriander."},
        {"name": "Overnight Oats", "img": "https://images.unsplash.com/photo-1517673400267-0251440c45dc?w=500", "cal": 310, "pro": 15, "cat": "Breakfast", "time": "5 min", "diff": "Easy",
         "ing": ["50g Oats", "150ml Milk", "Chia Seeds", "Honey", "Berries", "Almonds", "Vanilla Extract"],
         "steps": "1. Mix oats, milk, chia seeds in jar. 2. Add vanilla and honey. 3. Stir well. 4. Refrigerate overnight. 5. Morning: top with berries and almonds. 6. Eat cold."},
        {"name": "Lentil Soup (Dal)", "img": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=500", "cal": 280, "pro": 16, "cat": "Dinner", "time": "30 min", "diff": "Easy",
         "ing": ["100g Yellow Lentils", "Onion", "Tomato", "Garlic", "Turmeric", "Cumin", "Ghee"],
         "steps": "1. Wash lentils. 2. Pressure cook with water and turmeric. 3. Sauté onion, tomato, garlic in ghee. 4. Add cumin. 5. Mix with cooked lentils. 6. Simmer 5 min."},
        {"name": "Turkey Lettuce Wraps", "img": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=500", "cal": 250, "pro": 28, "cat": "Lunch", "time": "15 min", "diff": "Easy",
         "ing": ["150g Ground Turkey", "Lettuce Leaves", "Soy Sauce", "Garlic", "Ginger", "Spring Onions", "Sesame Oil"],
         "steps": "1. Cook turkey with garlic and ginger. 2. Add soy sauce and sesame oil. 3. Wash and dry lettuce leaves. 4. Spoon turkey mixture into leaves. 5. Top with spring onions. 6. Serve fresh."}
    ]

    return render_template("recipes.html", recipes=recipe_list)


@app.route("/diet", methods=["GET", "POST"])
def diet():
    if not is_logged_in():
        return redirect(url_for("login"))

    foods = []
    tc = tp = None

    conn = get_db()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        tc = int(request.form["calories"])
        tp = float(request.form["protein"])
        cur.execute("""
            SELECT * FROM food_items WHERE calories <= %s OR protein >= %s
            ORDER BY protein DESC, calories ASC
        """, (tc, tp))
        foods = cur.fetchall()
    else:
        cur.execute("SELECT * FROM food_items ORDER BY category, protein DESC")
        foods = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("diet.html", foods=foods, tc=tc, tp=tp)


@app.route("/add-meal", methods=["POST"])
def add_meal():
    if not is_logged_in():
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO meal_logs (user_id, food_name, calories, protein, log_date, meal_type)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (session["user_id"], request.form["food_name"], request.form["calories"],
          request.form["protein"], request.form["log_date"],
          request.form.get("meal_type", "Other")))
    conn.commit()
    cur.close()
    conn.close()

    flash("Meal logged successfully! 🍽️", "success")
    return redirect(url_for("report"))


@app.route("/add-exercise", methods=["POST"])
def add_exercise():
    if not is_logged_in():
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO exercise_logs (user_id, exercise_name, calories_burnt, duration_min, log_date)
        VALUES (%s, %s, %s, %s, %s)
    """, (session["user_id"], request.form["exercise_name"], request.form["calories_burnt"],
          request.form.get("duration", 0), request.form["log_date"]))
    conn.commit()
    cur.close()
    conn.close()

    flash("Exercise logged! Keep pushing! 💪", "success")
    return redirect(url_for("report"))


@app.route("/report")
def report():
    if not is_logged_in():
        return redirect(url_for("login"))

    uid = session["user_id"]
    start = date.today() - timedelta(days=6)
    end = date.today()

    conn = get_db()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT log_date, SUM(calories) AS consumed, SUM(protein) AS protein
        FROM meal_logs WHERE user_id=%s AND log_date BETWEEN %s AND %s
        GROUP BY log_date ORDER BY log_date
    """, (uid, start, end))
    meals = {str(r["log_date"]): r for r in cur.fetchall()}

    cur.execute("""
        SELECT log_date, SUM(calories_burnt) AS burnt, SUM(duration_min) AS mins
        FROM exercise_logs WHERE user_id=%s AND log_date BETWEEN %s AND %s
        GROUP BY log_date ORDER BY log_date
    """, (uid, start, end))
    exers = {str(r["log_date"]): r for r in cur.fetchall()}

    report_data = []
    for i in range(7):
        d = start + timedelta(days=i)
        ds = str(d)
        report_data.append({
            "date": ds,
            "day": d.strftime("%A"),
            "consumed": int(meals.get(ds, {}).get("consumed", 0) or 0),
            "protein": float(meals.get(ds, {}).get("protein", 0) or 0),
            "burnt": int(exers.get(ds, {}).get("burnt", 0) or 0),
            "mins": int(exers.get(ds, {}).get("mins", 0) or 0)
        })

    cur.close()
    conn.close()

    return render_template("report.html", report_data=report_data, today=date.today(),
                           report_json=json.dumps(report_data))


@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    if not is_logged_in():
        return redirect(url_for("login"))

    result = None
    user = get_user_data()

    if request.method == "POST":
        w = float(request.form["weight"])
        h = float(request.form["height"]) / 100
        bmi_val = round(w / (h * h), 1)

        if bmi_val < 18.5:
            cat = "Underweight"
            color = "#00d4ff"
            tip = "You need to eat more calories and protein."
        elif bmi_val < 25:
            cat = "Normal Weight"
            color = "#00ff88"
            tip = "Great job! Maintain your current lifestyle."
        elif bmi_val < 30:
            cat = "Overweight"
            color = "#ff8c00"
            tip = "Focus on cardio and reduce calorie intake."
        else:
            cat = "Obese"
            color = "#ff3366"
            tip = "Consult a doctor and start with light exercise."

        result = {"bmi": bmi_val, "cat": cat, "color": color, "tip": tip}

    return render_template("bmi.html", result=result, user=user)


if __name__ == "__main__":
    app.run(debug=True)