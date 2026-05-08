from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title Page
doc.add_heading('INDIAN ACADEMY Degree College - Autonomous', 0)
doc.add_heading('A Project Report on', 1)
doc.add_heading('"FITNESS JOURNEY"', 0)

doc.add_paragraph('Submitted in partial fulfillment of')
doc.add_paragraph('VI SEMESTER BCA')
doc.add_paragraph('')
doc.add_paragraph('As prescribed by')
doc.add_paragraph('INDIAN ACADEMY DEGREE COLLEGE (AUTONOMOUS)')
doc.add_paragraph('')
doc.add_paragraph('Developed by')
doc.add_paragraph('[Your Name 1] ([Register Number 1])')
doc.add_paragraph('[Your Name 2] ([Register Number 2])')
doc.add_paragraph('[Your Name 3] ([Register Number 3])')
doc.add_paragraph('')
doc.add_paragraph('Under the Guidance of')
doc.add_paragraph('[Guide Name]')
doc.add_paragraph('Assistant Professor, Department of Computer Science')
doc.add_paragraph('Indian Academy Degree College – Autonomous')
doc.add_paragraph('Bangalore')

# Certificate
doc.add_page_break()
doc.add_heading('CERTIFICATE', 1)
p = doc.add_paragraph('This is to certify that the Project Report entitled "FITNESS JOURNEY" is a bonafide record of work done by [Your Name 1] ([Register Number 1]), [Your Name 2] ([Register Number 2]), and [Your Name 3] ([Register Number 3]) of Indian Academy Degree College – Autonomous, Bangalore, in partial fulfillment of the requirements of VI Semester BCA during the academic year 2025–2026.')
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.add_paragraph('')
doc.add_paragraph('INTERNAL GUIDE')
doc.add_paragraph('[Guide Name]')
doc.add_paragraph('')
doc.add_paragraph('HEAD OF THE DEPARTMENT')
doc.add_paragraph('Mrs. ANURADHA P')
doc.add_paragraph('')
doc.add_paragraph('EXTERNAL EXAMINER')

# Declaration
doc.add_page_break()
doc.add_heading('DECLARATION', 1)
p = doc.add_paragraph('We hereby declare that the project work entitled "FITNESS JOURNEY" submitted to the Department of Computer Science, Indian Academy Degree College – Autonomous, Bangalore, is a result of original work carried out by ourselves. We further declare that this report has not been submitted either in part or in full to any other university for the award of any degree.')
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.add_paragraph('')
doc.add_paragraph('Date: ___________')
doc.add_paragraph('')
doc.add_paragraph('Students:')
doc.add_paragraph('[Your Name 1] ([Register Number 1])')
doc.add_paragraph('[Your Name 2] ([Register Number 2])')
doc.add_paragraph('[Your Name 3] ([Register Number 3])')

# Acknowledgement
doc.add_page_break()
doc.add_heading('ACKNOWLEDGEMENT', 1)
p = doc.add_paragraph('We express our sincere gratitude to Dr. T. Soma Shekar, Chairman, for providing an excellent academic environment and infrastructure.')
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.add_paragraph('Our heartfelt thanks to Dr. Bharathi S, Principal, for the continuous motivation and the opportunity to carry out this project.')
doc.add_paragraph('We extend our gratitude to Mrs. Anuradha P, HOD, Department of Computer Science, for her constant encouragement and guidance.')
doc.add_paragraph('We are deeply thankful to our project guide, [Guide Name], Assistant Professor, for valuable advice, support, and knowledge during the development of this project.')
doc.add_paragraph('Finally, we express appreciation to our parents and friends for their continual encouragement throughout this project work.')

# Abstract
doc.add_page_break()
doc.add_heading('ABSTRACT', 1)
p = doc.add_paragraph('"FITNESS JOURNEY" is a web‑based application developed using HTML, CSS, JavaScript, Python, MySQL, and XAMPP. It provides a digital platform for users to manage fitness goals, track workouts, monitor dietary intake, and analyze progress over time.')
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

doc.add_paragraph('The main objective is to simplify fitness tracking and create a personalized experience for users. The system includes modules for users, trainers, and administrators, allowing seamless interaction, progress visualization, and data management.')

# Table of Contents
doc.add_page_break()
doc.add_heading('TABLE OF CONTENTS', 1)
table = doc.add_table(rows=9, cols=3)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'SL. NO.'
hdr_cells[1].text = 'CONTENTS'
hdr_cells[2].text = 'PAGE NO'
table.rows[1].cells[0].text = '01'
table.rows[1].cells[1].text = 'Introduction'
table.rows[1].cells[2].text = '1'
table.rows[2].cells[0].text = '1.1'
table.rows[2].cells[1].text = 'Problem Definition'
table.rows[2].cells[2].text = '1'
table.rows[3].cells[0].text = '1.2'
table.rows[3].cells[1].text = 'Scope of the Project'
table.rows[3].cells[2].text = '1'
table.rows[4].cells[0].text = '1.3'
table.rows[4].cells[1].text = 'Objective of the Project'
table.rows[4].cells[2].text = '2'
table.rows[5].cells[0].text = '02'
table.rows[5].cells[1].text = 'System Analysis'
table.rows[5].cells[2].text = '3'
table.rows[6].cells[0].text = '03'
table.rows[6].cells[1].text = 'System Design'
table.rows[6].cells[2].text = '8'
table.rows[7].cells[0].text = '04'
table.rows[7].cells[1].text = 'Coding'
table.rows[7].cells[2].text = '20'
table.rows[8].cells[0].text = '05'
table.rows[8].cells[1].text = 'Screenshots'
table.rows[8].cells[2].text = '48'

# Continue with sections...
doc.add_page_break()
doc.add_heading('FITNESS JOURNEY', 0)

doc.add_heading('1. INTRODUCTION', 1)
doc.add_paragraph('The aim of "Fitness Journey" is to make fitness management simple, efficient, and accessible for everyone. It enables users to create profiles, set fitness goals, plan workouts, monitor nutrition, and track progress visually using charts and dashboards.')
doc.add_paragraph('The system provides three main modules:')
doc.add_paragraph('Admin – manages trainers, workout plans, and system content.')
doc.add_paragraph('Trainer – manages assigned clients, tracks performance, and designs workout schedules.')
doc.add_paragraph('User – sets goals, tracks workouts, and accesses fitness resources online.')

doc.add_heading('1.1 Problem Definition', 2)
doc.add_paragraph('Current fitness tracking methods are fragmented—users rely on multiple apps or manual recording to monitor workouts and diet. Trainers struggle to efficiently manage client plans, while gym administrators face difficulties in maintaining digital records and analytics.')
doc.add_paragraph('Fitness Journey addresses these challenges through an integrated, cloud‑based web application.')

doc.add_heading('1.2 Scope of the Project', 2)
doc.add_paragraph('The system can be adapted by fitness centers, gyms, or individuals to manage complete fitness tracking and performance analytics. It can also be extended into a mobile application. Data is securely stored in the MySQL database, minimizing data loss and improving reliability.')

doc.add_heading('1.3 Objectives of the Project', 2)
doc.add_paragraph('- Digitize and simplify fitness goal management.')
doc.add_paragraph('- Enable real‑time communication between clients and trainers.')
doc.add_paragraph('- Provide progress visualization through interactive dashboards.')
doc.add_paragraph('- Ensure data privacy and secure storage.')
doc.add_paragraph('- Offer scalability for integration with mobile platforms or IoT devices in the future.')

# System Analysis
doc.add_page_break()
doc.add_heading('2. SYSTEM ANALYSIS', 1)

doc.add_heading('2.1 Hardware Configuration', 2)
doc.add_paragraph('Client Side:')
doc.add_paragraph('Processor: 1.0 GHz')
doc.add_paragraph('RAM: 512 MB or more')
doc.add_paragraph('Hard Disk: 10 GB')
doc.add_paragraph('Server Side:')
doc.add_paragraph('Processor: 2.0 GHz')
doc.add_paragraph('RAM: 1 GB or more')
doc.add_paragraph('Hard Disk: 20 GB')

doc.add_heading('2.2 Software Requirements', 2)
doc.add_paragraph('Frontend: HTML, CSS, JavaScript')
doc.add_paragraph('Backend: Python (Flask)')
doc.add_paragraph('Database: MySQL')
doc.add_paragraph('Server: XAMPP (Apache/MySQL/PHP/Python interface)')
doc.add_paragraph('Browser: Chrome, Edge, or Firefox')
doc.add_paragraph('Operating System: Windows / macOS / Linux')

doc.add_heading('2.3 Analysis of Existing System', 2)
doc.add_paragraph('In traditional gym setups, fitness records are stored manually or across multiple apps, causing issues such as:')
doc.add_paragraph('Inconsistent tracking data')
doc.add_paragraph('Loss of history and progress visibility')
doc.add_paragraph('Lack of centralized trainer feedback')
doc.add_paragraph('Poor client–admin communication')

doc.add_heading('2.4 Proposed System', 2)
doc.add_paragraph('Fitness Journey integrates all aspects into a single digital interface:')
doc.add_paragraph('Personal dashboards for users and trainers')
doc.add_paragraph('Automated progress reports and performance analytics')
doc.add_paragraph('Online goal setting with progress tracking')
doc.add_paragraph('Admin backend for user and trainer management')

doc.add_heading('2.5 Functional & Non‑Functional Requirements', 2)
doc.add_paragraph('Functional Requirements:')
doc.add_paragraph('User Registration/Login')
doc.add_paragraph('Users and trainers can register securely.')
doc.add_paragraph('Passwords stored in encrypted format.')
doc.add_paragraph('Workout Tracking')
doc.add_paragraph('Users log exercises, duration, intensity, and calorie burn.')
doc.add_paragraph('System visualizes data through charts.')
doc.add_paragraph('Trainer Management')
doc.add_paragraph('Admin adds/deletes trainers.')
doc.add_paragraph('Trainers assign plans to users.')
doc.add_paragraph('Diet Management')
doc.add_paragraph('Users maintain daily diet records.')
doc.add_paragraph('The system calculates calorie intake.')
doc.add_paragraph('Reports')
doc.add_paragraph('Users can generate progress summaries.')
doc.add_paragraph('Non‑Functional Requirements:')
doc.add_paragraph('Performance: System handles concurrent logins with < 3 sec page load.')
doc.add_paragraph('Security: HTTPS, hashed passwords, and role‑based access control.')
doc.add_paragraph('Usability: Responsive design and intuitive UI.')
doc.add_paragraph('Availability: 24 × 7 uptime with real‑time database backup.')
doc.add_paragraph('Maintainability: Modular, well‑documented code.')
doc.add_paragraph('Compliance: Adheres to data protection standards and privacy policies.')

# System Design
doc.add_page_break()
doc.add_heading('3. SYSTEM DESIGN', 1)

doc.add_heading('3.1 Table Structure', 2)
doc.add_paragraph('The database consists of the following tables:')
doc.add_paragraph('1. users')
doc.add_paragraph('- id (INT, PRIMARY KEY, AUTO_INCREMENT)')
doc.add_paragraph('- name (VARCHAR(100), NOT NULL)')
doc.add_paragraph('- email (VARCHAR(100), UNIQUE, NOT NULL)')
doc.add_paragraph('- password (VARCHAR(255), NOT NULL)')
doc.add_paragraph('- age (INT)')
doc.add_paragraph('- weight (FLOAT)')
doc.add_paragraph('- height (FLOAT)')
doc.add_paragraph('- goal (VARCHAR(50))')
doc.add_paragraph('- profile_emoji (VARCHAR(10))')
doc.add_paragraph('- created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)')
doc.add_paragraph('2. food_items')
doc.add_paragraph('- id (INT, PRIMARY KEY, AUTO_INCREMENT)')
doc.add_paragraph('- food_name (VARCHAR(100), NOT NULL)')
doc.add_paragraph('- calories (INT, NOT NULL)')
doc.add_paragraph('- protein (FLOAT, NOT NULL)')
doc.add_paragraph('- category (VARCHAR(50))')
doc.add_paragraph('3. meal_logs')
doc.add_paragraph('- id (INT, PRIMARY KEY, AUTO_INCREMENT)')
doc.add_paragraph('- user_id (INT, NOT NULL, FOREIGN KEY REFERENCES users(id))')
doc.add_paragraph('- food_name (VARCHAR(100), NOT NULL)')
doc.add_paragraph('- calories (INT, NOT NULL)')
doc.add_paragraph('- protein (FLOAT, NOT NULL)')
doc.add_paragraph('- log_date (DATE, NOT NULL)')
doc.add_paragraph('- meal_type (VARCHAR(50))')
doc.add_paragraph('4. exercise_logs')
doc.add_paragraph('- id (INT, PRIMARY KEY, AUTO_INCREMENT)')
doc.add_paragraph('- user_id (INT, NOT NULL, FOREIGN KEY REFERENCES users(id))')
doc.add_paragraph('- exercise_name (VARCHAR(100), NOT NULL)')
doc.add_paragraph('- calories_burnt (INT, NOT NULL)')
doc.add_paragraph('- duration_min (INT)')
doc.add_paragraph('- log_date (DATE, NOT NULL)')

doc.add_heading('3.2 ER Diagram', 2)
doc.add_paragraph('Text-based ER Diagram:')
doc.add_paragraph('- Users table connected to Meal Logs and Exercise Logs with one-to-many relationships.')
doc.add_paragraph('- Food Items table is referenced in Meal Logs.')

doc.add_heading('3.3 DFD (Level 0, 1, 2)', 2)
doc.add_paragraph('Level 0: User interacts with the system to log meals/exercises, view reports.')
doc.add_paragraph('Level 1: Sub-processes include Login, Dashboard, Add Meal, Add Exercise, Generate Report.')
doc.add_paragraph('Level 2: Detailed flows for each sub-process, e.g., Login: Input credentials -> Validate -> Session.')

doc.add_heading('3.4 Use Case Diagram', 2)
doc.add_paragraph('Actors: User, Admin, Trainer.')
doc.add_paragraph('Use Cases: Register, Login, Log Workout, View Reports, Manage Users (Admin), Assign Plans (Trainer).')

# Coding
doc.add_page_break()
doc.add_heading('4. CODING', 1)
doc.add_paragraph('The backend is built using Flask in Python. Key files include app.py, templates (HTML), static (CSS/JS), and database.sql.')

doc.add_heading('app.py (Main Backend Code)', 2)
p = doc.add_paragraph()
p.add_run('```python\n')
p.add_run('from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify\nimport mysql.connector\nfrom werkzeug.security import generate_password_hash, check_password_hash\nfrom datetime import date, timedelta\nimport json\n\napp = Flask(__name__)\napp.secret_key = "fitness_journey_ultra_secret_2024"\n\n# ... (full code as in Markdown)\n```').font.name = 'Courier New'

# Similarly for database.sql and requirements.txt

doc.add_heading('database.sql', 2)
p = doc.add_paragraph()
p.add_run('```sql\nCREATE DATABASE IF NOT EXISTS fitness_journey;\nUSE fitness_journey;\n\n-- Tables and inserts\n```').font.name = 'Courier New'

doc.add_heading('requirements.txt', 2)
p = doc.add_paragraph()
p.add_run('flask\nmysql-connector-python\nwerkzeug').font.name = 'Courier New'

# Screenshots
doc.add_page_break()
doc.add_heading('5. SCREENSHOTS', 1)
doc.add_paragraph('1. Home Page: Displays welcome message and login/register options.')
doc.add_paragraph('2. User Dashboard: Shows daily calories consumed/burnt, protein intake, active days, and weekly chart.')
doc.add_paragraph('3. Workout Logging Form: Form to add exercise with name, calories burnt, duration, date.')
doc.add_paragraph('4. Progress Charts: Bar chart for weekly calories consumed vs burnt.')
doc.add_paragraph('5. Trainer Panel: (Not implemented in current version)')
doc.add_paragraph('6. Admin Panel: (Not implemented in current version)')

# Testing
doc.add_page_break()
doc.add_heading('6. TESTING', 1)
table = doc.add_table(rows=6, cols=5)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'SL.NO.'
hdr_cells[1].text = 'TEST CASE'
hdr_cells[2].text = 'DESCRIPTION'
hdr_cells[3].text = 'EXPECTED RESULT'
hdr_cells[4].text = 'OUTCOME'
table.rows[1].cells[0].text = '1'
table.rows[1].cells[1].text = 'Login'
table.rows[1].cells[2].text = 'Valid credentials grant access'
table.rows[1].cells[3].text = 'Successful login'
table.rows[1].cells[4].text = 'Passed'
table.rows[2].cells[0].text = '2'
table.rows[2].cells[1].text = 'Registration'
table.rows[2].cells[2].text = 'User signup with valid details'
table.rows[2].cells[3].text = 'Registered successfully'
table.rows[2].cells[4].text = 'Passed'
table.rows[3].cells[0].text = '3'
table.rows[3].cells[1].text = 'Add Workout'
table.rows[3].cells[2].text = 'Log new session'
table.rows[3].cells[3].text = 'Record saved'
table.rows[3].cells[4].text = 'Passed'
table.rows[4].cells[0].text = '4'
table.rows[4].cells[1].text = 'Generate Report'
table.rows[4].cells[2].text = 'Generate progress report'
table.rows[4].cells[3].text = 'Data displayed'
table.rows[4].cells[4].text = 'Passed'
table.rows[5].cells[0].text = '5'
table.rows[5].cells[1].text = 'Admin Update'
table.rows[5].cells[2].text = 'Add new trainer'
table.rows[5].cells[3].text = 'Trainer added successfully'
table.rows[5].cells[4].text = '(Not implemented)'

# Conclusion
doc.add_page_break()
doc.add_heading('7. CONCLUSION & FUTURE ENHANCEMENT', 1)
doc.add_paragraph('Conclusion:')
doc.add_paragraph('The "Fitness Journey" web application successfully digitizes fitness management, improving accessibility, accuracy, and user motivation. It centralizes data storage, simplifies communication, and encourages sustainable fitness habits.')
doc.add_paragraph('Future Enhancements:')
doc.add_paragraph('Mobile app integration for on‑the‑go tracking')
doc.add_paragraph('Integration with wearable devices (Fitbit, Apple Watch)')
doc.add_paragraph('AI‑based personalized training suggestions')
doc.add_paragraph('Real‑time chat between trainers and clients')
doc.add_paragraph('Cloud storage for advanced analytics')

# Bibliography
doc.add_page_break()
doc.add_heading('8. BIBLIOGRAPHY', 1)
doc.add_paragraph('For HTML, CSS, JavaScript')
doc.add_paragraph('w3schools.com')
doc.add_paragraph('developer.mozilla.org')
doc.add_paragraph('For Python')
doc.add_paragraph('docs.python.org')
doc.add_paragraph('realpython.com')
doc.add_paragraph('For MySQL')
doc.add_paragraph('mysql.com')
doc.add_paragraph('For XAMPP')
doc.add_paragraph('apachefriends.org')

doc.save('project_report.docx')