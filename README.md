Centralized Delay Analysis System for Steel Plant
A web-based industrial management system developed to monitor, record, and analyze production delays in a steel plant.
This project helps industries reduce downtime, improve productivity, and generate detailed delay analysis reports using a centralized platform.
📌 Project Overview
The Centralized Delay Analysis System is designed for steel plant operations where continuous production monitoring is important.
The system allows operators, supervisors, and administrators to enter delay information, track equipment downtime, analyze root causes, and generate reports.
The application provides a centralized database where all delay records are stored and managed efficiently.
🎯 Objectives
Monitor production delays in real-time
Reduce machine downtime
Improve operational efficiency
Generate automated reports
Analyze delay trends and root causes
Maintain centralized industrial data
🏭 Modules in the System
1. Login Module
Secure user authentication
Role-based access control
Admin and user login support
2. Dashboard Module
Displays total delays
Department-wise analysis
Downtime statistics
Graphical visualization using charts
3. Delay Entry Module
Users can enter:
Department Name
Equipment Name
Delay Category
Start Time
End Time
Delay Duration
Root Cause
Remarks
4. User Management Module
Add new users
Edit user details
Manage roles and permissions
5. Delay Reports Module
Generate:
Daily reports
Weekly reports
Monthly reports
Department-wise reports
⚙️ Technologies Used
Frontend
HTML5
CSS3
Bootstrap
JavaScript
Backend
Python Flask
Database
MySQL
MySQL Workbench
🖥️ System Architecture
Plain text
User Interface (HTML/CSS/JS)
            ↓
        Flask Backend
            ↓
       MySQL Database
            ↓
   Reports & Dashboard
📂 Project Structure
Bash
Centralized-Delay-Analysis/
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── delay_entry.html
│   ├── reports.html
│   ├── user_management.html
│
├── app.py
├── database.sql
├── requirements.txt
└── README.md
🔐 Features
Secure Login Authentication
Responsive Dashboard
Delay Tracking System
Department-wise Analysis
Equipment-wise Monitoring
Graphical Reports
MySQL Database Integration
User Management
Real-time Data Handling
📊 Example Delay Entry
Field
Example
Department
Rolling Mill
Equipment
Conveyor Belt
Delay Type
Mechanical
Start Time
10:00 AM
End Time
10:45 AM
Duration
45 Minutes
Root Cause
Motor Overheating
🚀 Installation Process
Step 1: Clone Repository
Bash
git clone https://github.com/your-username/centralized-delay-analysis.git
Step 2: Open Project Folder
Bash
cd centralized-delay-analysis
Step 3: Install Required Packages
Bash
pip install -r requirements.txt
Step 4: Configure MySQL Database
Create database in MySQL:
SQL
CREATE DATABASE delay_analysis;
Import the SQL file:
SQL
SOURCE database.sql;
Step 5: Run Flask Application
Bash
python app.py
Step 6: Open Browser
Plain text
http://127.0.0.1:5000
📈 Advantages of the System
Centralized data management
Improved production monitoring
Faster report generation
Reduced operational delays
Better decision-making
Increased productivity
🔮 Future Enhancements
AI-based delay prediction
IoT sensor integration
Email and SMS alerts
Cloud deployment
Mobile application support
Advanced analytics dashboard
👩‍💻 Developed By
Anjali
B.Tech – Computer Science Engineering
📄 License
This project is developed for educational and industrial learning purposes.
⭐ GitHub Note
If you like this project, give it a ⭐ on GitHub.
