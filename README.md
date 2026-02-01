# Django To-Do & Movie Tracker Application

This project is a Django-based web application developed to manage daily tasks and track movies with their descriptions.  
It demonstrates the use of Django’s core features such as project/app structure, ORM-based database operations, and template rendering.

## 📌 Project Overview
The application allows users to:
- Create, view, update, and delete tasks
- Add movies along with their descriptions
- Store and manage data using SQLite through Django ORM
- Render dynamic content using HTML templates and CSS styling

## 🛠️ Technologies Used
- Python  
- Django  
- SQLite (default Django database)  
- HTML, CSS  

## 📁 Project Structure
- **base/** – Main Django application containing models, views, URLs, templates, and static files  
- **myproject/** – Django project configuration files  
- **templates/** – Project-level HTML templates  
- **static/** – Project-level static files (CSS)  
- **db.sqlite3** – SQLite database  
- **manage.py** – Django management script  

## ⚙️ Database & Operations
- SQLite is used as the backend database for development
- All database operations are performed using **Django ORM**
- CRUD operations and filtering are implemented via views and Django shell

## ▶️ How to Run the Project
1. Clone the repository
2. Navigate to the project directory
3. Install Django:
   ```bash
   pip install django

   Apply migrations:

##4.Apply migrations:
python manage.py migrate

##5.Start the development server:
python manage.py runserver

##5.Open the browser and visit:
http://127.0.0.1:8000/

