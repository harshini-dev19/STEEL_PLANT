# Steel Plant Management & Attendance System

A Flask-based web application for managing steel plant workforce attendance, role-based dashboards (Admin, Employee, Trainer, Worker), and operational records.

## Project Structure
- `app.py` — Flask application entry point
- `routes/` — Authentication and attendance routes
- `models/` & `attendance_model.py` — Database models
- `services/` — Business logic for authentication and attendance
- `templates/` & `static/` — HTML templates, CSS, JavaScript, icons, images, and upload folders

## Local Setup
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py


exit()
:wq
@'
# Steel Plant Management & Attendance System

A Flask-based web application for managing steel plant workforce attendance, role-based dashboards (Admin, Employee, Trainer, Worker), and operational records.

## Project Structure
- `app.py` - Flask application entry point
- `routes/` - Authentication and attendance routes
- `models/` & `attendance_model.py` - Database models
- `services/` - Business logic for authentication and attendance
- `templates/` & `static/` - HTML templates, CSS, JavaScript, icons, images, and upload folders

## Local Setup
1. Create and activate virtual environment:
   python -m venv venv
   .\venv\Scripts\Activate.ps1
2. Install dependencies:
   pip install -r requirements.txt
3. Start the Flask server:
   python app.py

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Local SQLite databases (*.db, instance/) and environment files (.env) are excluded via .gitignore.  


#Test Login With the Seeded Accounts in app.pysetup_database() in app.py creates four users in database.db on startup:  

 Admin: admin@gmail.com / 123 / admin
 Employee: emp@gmail.com / 123 / employe
 Worker: worker@gmail.com / 123 / worker
 Trainer: trainer@gmail.com / 123 / trainer