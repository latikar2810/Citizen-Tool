# Citizen Tool

Citizen Tool is a web-based platform that allows citizens to report and track environmental and development-related issues in their locality. The system helps authorities and volunteers manage and resolve issues efficiently through role-based dashboards.

The platform focuses only on civic, environmental, and development issues and excludes crime-related reporting.

---

## 🚀 Features

- User registration and login system
- Role-based access:
  - Citizens
  - Volunteers
  - Authorities/Admin
- Issue reporting with description and images
- Issue tracking and status updates
- Dashboard views for managing reports
- Volunteer participation in issue resolution
- Structured issue management system

---

## 🛠️ Technology Stack

- Backend: Django (Python)
- Frontend: HTML, CSS, Bootstrap
- Database: SQLite (default Django database)
- Version Control: Git & GitHub

---
## 📂 Project Structure

Citizen-Tool/
│
├── accounts/ # Authentication & user management
├── dashboard/ # Dashboard views
├── issues/ # Issue reporting logic
├── templates/ # HTML templates
├── static/ # CSS, JS, images
├── manage.py
└── db.sqlite3


---

## ⚙️ Requirements

Install the following before running the project:

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment tool (recommended)

Python packages required:

- Django
- Pillow (for image uploads)

---

## 📦 Installation Guide

### 1. Clone the repository
```bash
git clone https://github.com/kshitiz-2003/Citizen-Tool.git
cd Citizen-Tool

2. Create virtual environment (recommended)
python -m venv venv
Activate it:
Mac/Linux
source venv/bin/activate
Windows
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt
If requirements file is not present:
pip install django pillow

4. Apply migrations
python manage.py makemigrations
python manage.py migrate

5. Create admin account
python manage.py createsuperuser

6. Run development server
python manage.py runserver
Open in browser:
http://127.0.0.1:8000/

📌 Future Improvements
Map-based issue visualization
Issue categorization improvements
Mobile-friendly interface
Notifications & updates
Government integration APIs

🤝 Contribution
Contributions and improvements are welcome. Fork the repository and submit a pull request.
I am the team leader:kshitiz-2003
Team Members are latikar2810 ,teotiah327-lab,harsh-sharmaG8

📄 License
This project is open-source and available under the MIT License.

👤 Author
Kshitiz Gupta
GitHub: https://github.com/kshitiz-2003


