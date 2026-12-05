# Tutoring Center Management System

## Project Overview

The Tutoring Center Management System is a database application designed to help a tutoring center manage students, tutors, specialties, locations, appointments, and tutor performance.

The application uses Python, SQLite, and Streamlit to provide a simple interface for managing records, scheduling appointments, and viewing activity reports.

## Technologies Used

- **Python** – Application programming language
- **SQLite** – Relational database management
- **Streamlit** – User interface
- **Pandas** – Displaying and organizing database information

## Features

### Dashboard
- View the total number of students, tutors, and appointments.
- View upcoming appointments.
- View appointments grouped by status.

### Student Management
- View student records.
- Add new students.
- Edit existing student information.
- Delete students when permitted.

### Tutor Management
- View tutor information and specialties.
- Add new tutors and their specialties.
- Edit tutor information and specialties.
- Delete tutors when permitted.

### Appointment Scheduling and Management
- Schedule appointments between students and tutors.
- Select appointment dates, times, and locations.
- View existing appointments.
- Edit appointment information and status.
- Prevent tutors from being scheduled for two appointments during the same time slot.

### Activity Reports
- View appointment totals by tutor.
- View appointment totals by specialty.
- View appointment totals by date.
- Filter reports by date range and appointment status.
- Export appointment details as a CSV file.

## Database Structure

The project uses a relational SQLite database containing nine tables:

1. `STUDENT`
2. `TUTOR`
3. `TUTOR_SPECIALTY`
4. `LOCATION`
5. `IN_PERSON_LOCATION`
6. `ONLINE_LOCATION`
7. `TUTOR_LOCATION`
8. `APPOINTMENT`
9. `TUTOR_PERFORMANCE`

The database uses primary keys and foreign keys to maintain relationships between records and enforce referential integrity.

## Project Files

| File | Description |
|---|---|
| `app.py` | Main Streamlit application |
| `tutoring_center_project_queries.sql` | SQL queries used for database reporting and analysis |
| `requirements.txt` | Required Python libraries |
| `README.md` | Project documentation |
| `tutoring_center.db` | SQLite database, created automatically when the application runs |

## Installation and Setup

### 1. Install the required libraries

Open the terminal in GitHub Codespaces and run:

```bash
pip install -r requirements.txt
```

### 2. Run the application

Enter the following command:

```bash
streamlit run app.py
```

### 3. Open the application

Streamlit will start the application and provide a link to open it in your browser.

The SQLite database and its tables are initialized automatically when the application starts. Sample records are also inserted to provide data for testing and demonstration.

## Sample Data

The database includes sample records for students, tutors, tutor specialties, locations, appointments, and tutor performance.

The sample data allows users to explore the application's features and generate reports without having to enter all records manually.

## Purpose of the Project

The purpose of this project is to demonstrate the design and implementation of a relational database application. It combines database creation, SQL queries, relationships, CRUD operations, data validation, appointment scheduling, and reporting in one application.