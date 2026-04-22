# 🏥 Ärzteportal (Doctors Portal) — Project Template

This repository is a **Django-based template application** designed for practicing a real-world coding task.

---

## 🎯 Purpose
- **Job Application Practice:** This project is a small test/template for a typical job application task where you need to build a doctors portal. Users can manage appointments and related data.
- **Real-World Preparation:** It is meant as preparation for an actual company's take-home assignment, testing your backend and API design skills.

---

## 🚀 Quick Setup

Follow these steps to get the project up and running locally:

### 1. Clone the repository
```bash
git clone https://github.com/Greedrache/-rzteportal .
```

### 2. Create and activate a Virtual Environment
It is highly recommended to isolate your dependencies using a virtual environment.
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Unix / macOS
source venv/bin/activate
```

### 3. Install requirements
```bash
pip install -r requirements.txt
```

### 4. Database Setup & Run Server
Prepare your local SQLite database and spin up the development server:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

---

## 💡 Notes
- **Template Nature:** The app is a template to emulate a real company's assignment. Your goal is to implement features for appointments, scheduling, and basic user flows.
- **Extensibility:** You can easily extend the project by adding new models, serializers, REST views, and frontend components as needed for your submission or practice.

---

## 📜 License
- **No license included.** Add a license file (`LICENSE`) if you plan to publish this repository as an open-source project.
