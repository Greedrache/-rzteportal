# Ärztepotal (Doctors Portal) — Project Template

This repository is a Django-based template application for practicing a real-world coding task.

Purpose
- This project is a small test/template for a job application task: build a doctors portal where users can manage appointments and related data.
- It is meant as preparation for an actual company's take-home assignment.

Quick setup

1. Clone the repository:

```bash
git clone https://github.com/Greedrache/-rzteportal .
```

2. (Optional) create and activate a virtual environment, then install requirements:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Unix / macOS
source venv/bin/activate

pip install -r requirements.txt
```

3. Prepare the database and run the development server:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Notes
- The app is a template to emulate a real company's assignment: implement features for appointments, scheduling, and basic user flows.
- You can extend the project by adding models, serializers, views, and frontend components as needed for your submission or practice.

License
- No license included. Add a license file if you plan to publish this repository.
