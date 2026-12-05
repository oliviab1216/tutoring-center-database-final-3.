import sqlite3
from datetime import date
from pathlib import Path
import pandas as pd
import streamlit as st
st.set_page_config(
    page_title="Tutoring Center Manager",
    page_icon="📚",
    layout="wide"
)
DB = Path(__file__).with_name("tutoring_center.db")
def connect():
    conn = sqlite3.connect(DB)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
def initialize():
    with connect() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS STUDENT (
            Student_ID INTEGER PRIMARY KEY,
            First_Name TEXT NOT NULL,
            Last_Name TEXT NOT NULL,
            Email TEXT NOT NULL,
            Major TEXT NOT NULL,
            Classification TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS TUTOR (
            Tutor_ID INTEGER PRIMARY KEY,
            First_Name TEXT NOT NULL,
            Last_Name TEXT NOT NULL,
            Email TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS TUTOR_SPECIALTY (
            Tutor_ID INTEGER NOT NULL,
            Specialty TEXT NOT NULL,
            PRIMARY KEY (Tutor_ID, Specialty),
            FOREIGN KEY (Tutor_ID)
                REFERENCES TUTOR(Tutor_ID)
        );
        CREATE TABLE IF NOT EXISTS LOCATION (
            Location_ID INTEGER PRIMARY KEY,
            Location_Type TEXT NOT NULL
            CHECK (Location_Type IN ('In-Person', 'Online'))
        );
        CREATE TABLE IF NOT EXISTS IN_PERSON_LOCATION (
            Location_ID INTEGER PRIMARY KEY,
            Room_Num TEXT,
            Street TEXT NOT NULL,
            City TEXT NOT NULL,
            State TEXT NOT NULL,
            Zip TEXT NOT NULL,
            FOREIGN KEY (Location_ID)
                REFERENCES LOCATION(Location_ID)
        );
        CREATE TABLE IF NOT EXISTS ONLINE_LOCATION (
            Location_ID INTEGER PRIMARY KEY,
            Website_URL TEXT NOT NULL,
            FOREIGN KEY (Location_ID)
                REFERENCES LOCATION(Location_ID)
        );
        CREATE TABLE IF NOT EXISTS TUTOR_LOCATION (
            Tutor_ID INTEGER NOT NULL,
            Location_ID INTEGER NOT NULL,
            Resource TEXT,
            PRIMARY KEY (Tutor_ID, Location_ID),
            FOREIGN KEY (Tutor_ID)
                REFERENCES TUTOR(Tutor_ID),
            FOREIGN KEY (Location_ID)
                REFERENCES LOCATION(Location_ID)
        );
        CREATE TABLE IF NOT EXISTS APPOINTMENT (
            Appointment_ID INTEGER PRIMARY KEY,
            Student_ID INTEGER NOT NULL,
            Tutor_ID INTEGER NOT NULL,
            Location_ID INTEGER NOT NULL,
            Date TEXT NOT NULL,
            TimeSlot TEXT NOT NULL,
            Status TEXT NOT NULL,
            FOREIGN KEY (Student_ID)
                REFERENCES STUDENT(Student_ID),
            FOREIGN KEY (Tutor_ID)
                REFERENCES TUTOR(Tutor_ID),
            FOREIGN KEY (Location_ID)
                REFERENCES LOCATION(Location_ID)
        );
        CREATE TABLE IF NOT EXISTS TUTOR_PERFORMANCE (
            Performance_ID INTEGER PRIMARY KEY,
            Appointment_ID INTEGER NOT NULL UNIQUE,
            Star_Rating INTEGER NOT NULL,
            Improvement_Percentage INTEGER NOT NULL,
            Review_Date TEXT NOT NULL,
            FOREIGN KEY (Appointment_ID)
                REFERENCES APPOINTMENT(Appointment_ID)
        );
        """)
def get_tables():
    with connect() as conn:
        return pd.read_sql_query("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            ORDER BY name
        """, conn)
def populate_database():
    with connect() as conn:
        conn.executemany("""
            INSERT OR IGNORE INTO STUDENT
            VALUES (?, ?, ?, ?, ?, ?)
        """, [
            (101, 'Faye', 'Greene', 'fayegreene@students.school.edu', 'Computer Science', 'Junior'),
            (102, 'Olivia', 'Bennett', 'oliviabennet@students.school.edu', 'Biology', 'Sophomore'),
            (103, 'Brock', 'Lesnar', 'brocklesnar1@students.school.edu', 'Business', 'Senior'),
            (104, 'Bennet', 'Ben', 'bennetben@students.school.edu', 'Mathematics', 'Senior'),
            (105, 'Jane', 'Smithry', 'janesmithry@students.school.edu', 'Chemistry', 'Freshman'),
            (106, 'Dylan', 'Patel', 'dylanpatel@students.school.edu', 'Economics', 'Junior'),
            (107, 'Beyonce', 'Knowles', 'beyonceknowles@students.school.edu', 'Psychology', 'Sophomore'),
            (108, 'McKenna', 'Grace', 'mckennagrace@students.school.edu', 'Political Science', 'Junior'),
            (109, 'Sydney', 'Sweeney', 'sydneysweeney@students.school.edu', 'Data Science', 'Senior'),
            (110, 'Peyton', 'List', 'peytonlist@students.school.edu', 'Physics', 'Freshman'),
            (111, 'Quincy', 'Jones', 'quincyjones@students.school.edu', 'English', 'Sophomore'),
            (112, 'Bob', 'Ross', 'bobross@students.school.edu', 'Accounting', 'Junior'),
            (113, 'Torrance', 'Shipman', 'torranceshipman@students.school.edu', 'Computer Science', 'Freshman'),
            (114, 'Zack', 'Martin', 'zackmartin@students.school.edu', 'Sociology', 'Senior'),
            (115, 'Reese', 'Witherspoon', 'reesewitherspoon@students.school.edu', 'Fashion Merchandising', 'Junior')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO TUTOR
            VALUES (?, ?, ?, ?)
        """, [
            (1, 'Elle', 'Woods', 'ellewoods@tutors.school.edu'),
            (2, 'Chris', 'Walker', 'chriswalker@tutors.school.edu'),
            (3, 'Becca', 'Baby', 'beccababy@tutors.school.edu'),
            (4, 'Marcus', 'Mayhem', 'marcusmayhem@tutors.school.edu'),
            (5, 'Ramona', 'Baptiste', 'simonebaptiste@tutors.school.edu'),
            (6, 'Julian', 'Mercer', 'julianmercer@tutors.school.edu'),
            (7, 'Nadia', 'Okafor', 'nadiaokafor@tutors.school.edu'),
            (8, 'Trevor', 'Hollis', 'trevorhollis@tutors.school.edu')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO TUTOR_SPECIALTY
            VALUES (?, ?)
        """, [
            (1, 'Professional Writing'),
            (1, 'Database Systems'),
            (2, 'Calculus III'),
            (2, 'Linear Algebra'),
            (3, 'Organic Chemistry'),
            (3, 'General Biology'),
            (4, 'Statistics'),
            (4, 'Microeconomics'),
            (5, 'Python Programming'),
            (5, 'Data Structures'),
            (6, 'General Physics'),
            (6, 'Finite Mathematics'),
            (7, 'Accounting'),
            (8, 'Research Methods')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO LOCATION
            VALUES (?, ?)
        """, [
            (10, 'In-Person'),
            (11, 'In-Person'),
            (20, 'In-Person'),
            (21, 'In-Person'),
            (22, 'In-Person'),
            (30, 'Online'),
            (31, 'Online'),
            (32, 'Online'),
            (33, 'Online'),
            (34, 'Online')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO IN_PERSON_LOCATION
            VALUES (?, ?, ?, ?, ?, ?)
        """, [
            (10, 'Room 104', '121 Clark Ave', 'Atlanta', 'GA', '30314'),
            (11, 'Room 202', '121 Clark Ave', 'Atlanta', 'GA', '30314'),
            (20, 'Room 345', '123 Fayetta Blvd', 'Atlanta', 'GA', '30314'),
            (21, 'Room 233', '123 Fayetta Blvd', 'Atlanta', 'GA', '30314'),
            (22, 'Room 122', '123 Fayetta Blvd', 'Atlanta', 'GA', '30314')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO ONLINE_LOCATION
            VALUES (?, ?)
        """, [
            (30, 'https://fakewebsite.tutoringcenter.edu/meeting/12344'),
            (31, 'https://fakewebsite.tutoringcenter.edu/meeting/12367'),
            (32, 'https://fakewebsite.tutoringcenter.edu/meeting/12348'),
            (33, 'https://fakewebsite.tutoringcenter.edu/meeting/12364'),
            (34, 'https://fakewebsite.tutoringcenter.edu/meeting/12399')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO TUTOR_LOCATION
            VALUES (?, ?, ?)
        """, [
            (1, 10, 'Writing Lab'),
            (1, 31, 'Online Writing Center Portal'),
            (2, 20, 'Graphing Calculators'),
            (2, 32, 'Digital Whiteboard'),
            (3, 20, 'Molecular Model Kit'),
            (3, 11, 'Biology Lab Slides'),
            (4, 30, 'Shared Excel Templates'),
            (5, 22, 'Dual-Monitor Coding Station'),
            (5, 33, 'VS Code Live Share'),
            (6, 21, 'Physics Formulas'),
            (7, 34, 'Workbooks'),
            (8, 10, 'APA Style Guides')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO APPOINTMENT
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, [
            (1001, 101, 1, 10, '2026-12-02', '10:00 AM - 11:00 AM', 'Scheduled'),
            (1002, 102, 3, 11, '2026-12-02', '01:00 PM - 02:00 PM', 'Scheduled'),
            (1003, 103, 4, 20, '2026-12-03', '03:00 PM - 04:00 PM', 'Pending'),
            (1004, 104, 2, 21, '2026-12-04', '11:00 AM - 12:00 PM', 'Scheduled'),
            (1005, 105, 3, 20, '2026-12-05', '02:00 PM - 03:00 PM', 'Completed'),
            (1006, 106, 1, 30, '2026-12-06', '04:00 PM - 05:00 PM', 'Cancelled'),
            (1007, 101, 2, 31, '2026-12-07', '09:00 AM - 10:00 AM', 'Scheduled'),
            (1008, 102, 4, 32, '2026-12-08', '02:00 PM - 03:00 PM', 'Pending'),
            (1009, 103, 1, 33, '2026-12-09', '04:00 PM - 05:00 PM', 'Scheduled'),
            (1010, 107, 8, 10, '2026-12-10', '10:00 AM - 11:00 AM', 'Scheduled'),
            (1011, 108, 1, 31, '2026-12-10', '01:00 PM - 02:00 PM', 'Completed'),
            (1012, 109, 5, 22, '2026-12-11', '11:00 AM - 12:00 PM', 'Scheduled'),
            (1013, 110, 6, 21, '2026-12-11', '03:00 PM - 04:00 PM', 'Scheduled'),
            (1014, 111, 8, 10, '2026-12-12', '09:00 AM - 10:00 AM', 'Pending'),
            (1015, 112, 7, 34, '2026-12-12', '02:00 PM - 03:00 PM', 'Scheduled'),
            (1016, 113, 5, 33, '2026-12-13', '04:00 PM - 05:00 PM', 'Scheduled')
        ])
        conn.executemany("""
            INSERT OR IGNORE INTO TUTOR_PERFORMANCE
            VALUES (?, ?, ?, ?, ?)
        """, [
            (90001, 1001, 5, 5, '2026-12-02'),
            (90002, 1002, 4, 7, '2026-12-02'),
            (90003, 1003, 3, 10, '2026-12-03'),
            (90004, 1004, 2, 8, '2026-12-04'),
            (90005, 1005, 2, 8, '2026-12-05'),
            (90006, 1006, 4, 9, '2026-12-06'),
            (90007, 1007, 3, 6, '2026-12-07'),
            (90008, 1008, 5, 4, '2026-12-08'),
            (90009, 1009, 2, 6, '2026-12-09'),
            (90010, 1010, 4, 9, '2026-12-10'),
            (90011, 1011, 4, 7, '2026-12-10'),
            (90012, 1012, 3, 10, '2026-12-11')
        ])
def show_dashboard():
    st.header("Dashboard")
    with connect() as conn:
        students = conn.execute(
            "SELECT COUNT(*) FROM STUDENT"
        ).fetchone()[0]
        tutors = conn.execute(
            "SELECT COUNT(*) FROM TUTOR"
        ).fetchone()[0]
        appointments = conn.execute(
            "SELECT COUNT(*) FROM APPOINTMENT"
        ).fetchone()[0]
        upcoming = conn.execute("""
            SELECT COUNT(*)
            FROM APPOINTMENT
            WHERE Date >= date('now')
            AND Status IN ('Scheduled', 'Pending')
        """).fetchone()[0]
        status_data = pd.read_sql_query("""
            SELECT Status, COUNT(*) AS Total
            FROM APPOINTMENT
            GROUP BY Status
        """, conn)
        upcoming_data = pd.read_sql_query("""
            SELECT
                a.Date,
                a.TimeSlot,
                s.First_Name || ' ' || s.Last_Name AS Student,
                t.First_Name || ' ' || t.Last_Name AS Tutor,
                a.Status
            FROM APPOINTMENT AS a
            INNER JOIN STUDENT AS s ON a.Student_ID = s.Student_ID
            INNER JOIN TUTOR AS t ON a.Tutor_ID = t.Tutor_ID
            WHERE a.Date >= date('now')
            AND a.Status IN ('Scheduled', 'Pending')
            ORDER BY a.Date, a.TimeSlot
        """, conn)
    a, b, c, d = st.columns(4)
    a.metric("Students", students)
    b.metric("Tutors", tutors)
    c.metric("Appointments", appointments)
    d.metric("Upcoming", upcoming)
    st.subheader("Appointments by Status")
    st.bar_chart(status_data.set_index("Status"))
    st.subheader("Upcoming Appointments")
    st.dataframe(upcoming_data, use_container_width=True, hide_index=True)
def show_students():
    st.header("Student Management")
    view_tab, add_tab, edit_tab, delete_tab = st.tabs([
        "View Students", "Add Student", "Edit Student", "Delete Student"
    ])
    with view_tab:
        with connect() as conn:
            data = pd.read_sql_query("""
                SELECT * FROM STUDENT
                ORDER BY Last_Name, First_Name
            """, conn)
        st.dataframe(data, use_container_width=True, hide_index=True)
    with add_tab:
        with st.form("add_student"):
            student_id = st.number_input("Student ID", min_value=1, step=1)
            first = st.text_input("First Name")
            last = st.text_input("Last Name")
            email = st.text_input("Email")
            major = st.text_input("Major")
            classification = st.selectbox(
                "Classification",
                ["Freshman", "Sophomore", "Junior", "Senior", "Graduate"]
            )
            submitted = st.form_submit_button("Add Student")
        if submitted:
            if first.strip() == "" or last.strip() == "":
                st.error("Enter the student's first and last name.")
            elif email.strip() == "" or major.strip() == "":
                st.error("Enter the student's email and major.")
            else:
                try:
                    with connect() as conn:
                        conn.execute("""
                            INSERT INTO STUDENT
                            VALUES (?, ?, ?, ?, ?, ?)
                        """, (
                            int(student_id), first.strip(), last.strip(),
                            email.strip(), major.strip(), classification
                        ))
                    st.success("Student added.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("That Student ID already exists.")
    with edit_tab:
        with connect() as conn:
            data = pd.read_sql_query(
                "SELECT * FROM STUDENT ORDER BY Last_Name", conn
            )
        if len(data) == 0:
            st.info("There are no students.")
        else:
            selected = st.selectbox("Choose Student ID", data["Student_ID"])
            current = data[data["Student_ID"] == selected].iloc[0]
            with st.form("edit_student"):
                first = st.text_input("First Name", current["First_Name"])
                last = st.text_input("Last Name", current["Last_Name"])
                email = st.text_input("Email", current["Email"])
                major = st.text_input("Major", current["Major"])
                classes = [
                    "Freshman", "Sophomore", "Junior", "Senior", "Graduate"
                ]
                old_class = current["Classification"]
                if old_class not in classes:
                    classes.append(old_class)
                classification = st.selectbox(
                    "Classification", classes, index=classes.index(old_class)
                )
                submitted = st.form_submit_button("Save Changes")
            if submitted:
                if first.strip() == "" or last.strip() == "":
                    st.error("Names cannot be blank.")
                else:
                    with connect() as conn:
                        conn.execute("""
                            UPDATE STUDENT
                            SET First_Name=?, Last_Name=?, Email=?,
                                Major=?, Classification=?
                            WHERE Student_ID=?
                        """, (
                            first.strip(), last.strip(), email.strip(),
                            major.strip(), classification, int(selected)
                        ))
                    st.success("Student updated.")
                    st.rerun()
    with delete_tab:
        with connect() as conn:
            data = pd.read_sql_query("""
                SELECT Student_ID, First_Name, Last_Name
                FROM STUDENT ORDER BY Last_Name
            """, conn)
        if len(data) == 0:
            st.info("There are no students.")
        else:
            selected = st.selectbox(
                "Choose Student ID to delete",
                data["Student_ID"],
                key="student_delete"
            )
            confirm = st.checkbox("I want to delete this student.")
            if st.button("Delete Student", disabled=not confirm):
                try:
                    with connect() as conn:
                        conn.execute(
                            "DELETE FROM STUDENT WHERE Student_ID=?",
                            (int(selected),)
                        )
                    st.success("Student deleted.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error(
                        "This student has appointments and cannot be deleted."
                    )
def show_tutors():
    st.header("Tutor Management")
    view_tab, add_tab, edit_tab, delete_tab = st.tabs([
        "View Tutors", "Add Tutor", "Edit Tutor", "Delete Tutor"
    ])
    with view_tab:
        with connect() as conn:
            data = pd.read_sql_query("""
                SELECT Tutor_ID, First_Name, Last_Name, Email
                FROM TUTOR
                ORDER BY Last_Name
            """, conn)
            specialty_names = []
            for i in range(len(data)):
                tutor_id = data.iloc[i]["Tutor_ID"]
                specialties = conn.execute("""
                    SELECT Specialty
                    FROM TUTOR_SPECIALTY
                    WHERE Tutor_ID=?
                    ORDER BY Specialty
                """, (int(tutor_id),)).fetchall()
                specialty_text = ""
                for specialty in specialties:
                    if specialty_text != "":
                        specialty_text = specialty_text + ", "
                    specialty_text = specialty_text + specialty[0]
                specialty_names.append(specialty_text)
            data["Specialties"] = specialty_names
        st.dataframe(data, use_container_width=True, hide_index=True)
    with add_tab:
        st.write("Enter specialties separated by commas.")
        with st.form("add_tutor"):
            tutor_id = st.number_input("Tutor ID", min_value=1, step=1)
            first = st.text_input("First Name")
            last = st.text_input("Last Name")
            email = st.text_input("Email")
            specialties = st.text_input("Specialties")
            submitted = st.form_submit_button("Add Tutor")
        if submitted:
            specialty_list = specialties.split(",")
            if first.strip() == "" or last.strip() == "" or email.strip() == "":
                st.error("Complete all tutor information.")
            elif specialties.strip() == "":
                st.error("Enter at least one specialty.")
            else:
                try:
                    with connect() as conn:
                        conn.execute(
                            "INSERT INTO TUTOR VALUES (?, ?, ?, ?)",
                            (int(tutor_id), first.strip(), last.strip(), email.strip())
                        )
                        for specialty in specialty_list:
                            if specialty.strip() != "":
                                conn.execute(
                                    "INSERT INTO TUTOR_SPECIALTY VALUES (?, ?)",
                                    (int(tutor_id), specialty.strip())
                                )
                    st.success("Tutor added.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error("That Tutor ID already exists.")
    with edit_tab:
        with connect() as conn:
            data = pd.read_sql_query("""
                SELECT Tutor_ID, First_Name, Last_Name, Email
                FROM TUTOR
                ORDER BY Last_Name
            """, conn)
            specialty_names = []
            for i in range(len(data)):
                tutor_id = data.iloc[i]["Tutor_ID"]
                specialties = conn.execute("""
                    SELECT Specialty
                    FROM TUTOR_SPECIALTY
                    WHERE Tutor_ID=?
                    ORDER BY Specialty
                """, (int(tutor_id),)).fetchall()
                specialty_text = ""
                for specialty in specialties:
                    if specialty_text != "":
                        specialty_text = specialty_text + ", "
                    specialty_text = specialty_text + specialty[0]
                specialty_names.append(specialty_text)
            data["Specialties"] = specialty_names
        if len(data) == 0:
            st.info("There are no tutors.")
        else:
            selected = st.selectbox(
                "Choose Tutor ID", data["Tutor_ID"], key="edit_tutor"
            )
            current = data[data["Tutor_ID"] == selected].iloc[0]
            current_specialties = current["Specialties"]
            with st.form("update_tutor"):
                first = st.text_input("First Name", current["First_Name"])
                last = st.text_input("Last Name", current["Last_Name"])
                email = st.text_input("Email", current["Email"])
                specialties = st.text_input(
                    "Specialties (comma separated)", current_specialties
                )
                submitted = st.form_submit_button("Save Changes")
            if submitted:
                if first.strip() == "" or last.strip() == "" or email.strip() == "":
                    st.error("Complete all tutor information.")
                elif specialties.strip() == "":
                    st.error("Enter at least one specialty.")
                else:
                    with connect() as conn:
                        conn.execute("""
                            UPDATE TUTOR
                            SET First_Name=?, Last_Name=?, Email=?
                            WHERE Tutor_ID=?
                        """, (first.strip(), last.strip(), email.strip(), int(selected)))
                        conn.execute(
                            "DELETE FROM TUTOR_SPECIALTY WHERE Tutor_ID=?",
                            (int(selected),)
                        )
                        for specialty in specialties.split(","):
                            if specialty.strip() != "":
                                conn.execute(
                                    "INSERT INTO TUTOR_SPECIALTY VALUES (?, ?)",
                                    (int(selected), specialty.strip())
                                )
                    st.success("Tutor updated.")
                    st.rerun()
    with delete_tab:
        with connect() as conn:
            data = pd.read_sql_query("""
                SELECT Tutor_ID, First_Name, Last_Name
                FROM TUTOR ORDER BY Last_Name
            """, conn)
        if len(data) == 0:
            st.info("There are no tutors.")
        else:
            selected = st.selectbox(
                "Choose Tutor ID to delete", data["Tutor_ID"],
                key="delete_tutor"
            )
            confirm = st.checkbox("I want to delete this tutor.")
            if st.button("Delete Tutor", disabled=not confirm):
                try:
                    with connect() as conn:
                        conn.execute(
                            "DELETE FROM TUTOR_SPECIALTY WHERE Tutor_ID=?",
                            (int(selected),)
                        )
                        conn.execute(
                            "DELETE FROM TUTOR_LOCATION WHERE Tutor_ID=?",
                            (int(selected),)
                        )
                        conn.execute(
                            "DELETE FROM TUTOR WHERE Tutor_ID=?",
                            (int(selected),)
                        )
                    st.success("Tutor deleted.")
                    st.rerun()
                except sqlite3.IntegrityError:
                    st.error(
                        "This tutor has appointments and cannot be deleted."
                    )
def show_appointments():
    st.header("Appointment Scheduling and Management")
    schedule_tab, view_tab, edit_tab = st.tabs([
        "Schedule Appointment", "View Appointments", "Manage Appointments"
    ])
    time_slots = [
        "09:00 AM - 10:00 AM",
        "10:00 AM - 11:00 AM",
        "11:00 AM - 12:00 PM",
        "12:00 PM - 01:00 PM",
        "01:00 PM - 02:00 PM",
        "02:00 PM - 03:00 PM",
        "03:00 PM - 04:00 PM",
        "04:00 PM - 05:00 PM"
    ]
    with schedule_tab:
        with connect() as conn:
            students = pd.read_sql_query("""
                SELECT Student_ID, First_Name, Last_Name
                FROM STUDENT ORDER BY Last_Name
            """, conn)
            tutors = pd.read_sql_query("""
                SELECT Tutor_ID, First_Name, Last_Name
                FROM TUTOR ORDER BY Last_Name
            """, conn)
            locations = pd.read_sql_query(
                "SELECT Location_ID, Location_Type FROM LOCATION", conn
            )
        if len(students) == 0 or len(tutors) == 0 or len(locations) == 0:
            st.warning("Add students, tutors, and locations before booking.")
        else:
            student_names = []
            for i in range(len(students)):
                student_names.append(
                    str(students.iloc[i]["Student_ID"]) + " - " +
                    students.iloc[i]["First_Name"] + " " +
                    students.iloc[i]["Last_Name"]
                )
            tutor_names = []
            for i in range(len(tutors)):
                tutor_names.append(
                    str(tutors.iloc[i]["Tutor_ID"]) + " - " +
                    tutors.iloc[i]["First_Name"] + " " +
                    tutors.iloc[i]["Last_Name"]
                )
            location_names = []
            for i in range(len(locations)):
                location_names.append(
                    str(locations.iloc[i]["Location_ID"]) + " - " +
                    locations.iloc[i]["Location_Type"]
                )
            with st.form("schedule_appointment"):
                student_choice = st.selectbox("Student", student_names)
                tutor_choice = st.selectbox("Tutor", tutor_names)
                location_choice = st.selectbox("Location", location_names)
                appointment_date = st.date_input(
                    "Date", min_value=date.today()
                )
                time_choice = st.selectbox("Time Slot", time_slots)
                submitted = st.form_submit_button("Schedule Appointment")
            if submitted:
                student_id = students.iloc[
                    student_names.index(student_choice)
                ]["Student_ID"]
                tutor_id = tutors.iloc[
                    tutor_names.index(tutor_choice)
                ]["Tutor_ID"]
                location_id = locations.iloc[
                    location_names.index(location_choice)
                ]["Location_ID"]
                with connect() as conn:
                    conflict = conn.execute("""
                        SELECT Appointment_ID
                        FROM APPOINTMENT
                        WHERE Tutor_ID=? AND Date=? AND TimeSlot=?
                        AND Status IN ('Scheduled', 'Pending')
                    """, (
                        int(tutor_id), str(appointment_date), time_choice
                    )).fetchone()
                    if conflict:
                        st.error("This tutor already has an appointment at that time.")
                    else:
                        last_id = conn.execute("""
                            SELECT MAX(Appointment_ID)
                            FROM APPOINTMENT
                        """).fetchone()[0]
                        if last_id is None:
                            new_id = 1001
                        else:
                            new_id = last_id + 1
                        conn.execute("""
                            INSERT INTO APPOINTMENT
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (
                            new_id, int(student_id), int(tutor_id),
                            int(location_id), str(appointment_date),
                            time_choice, "Scheduled"
                        ))
                        st.success("Appointment scheduled.")
                        st.rerun()
    with view_tab:
        with connect() as conn:
            data = pd.read_sql_query("""
                SELECT
                    a.Appointment_ID, a.Date, a.TimeSlot,
                    s.First_Name || ' ' || s.Last_Name AS Student,
                    t.First_Name || ' ' || t.Last_Name AS Tutor,
                    l.Location_Type AS Location, a.Status
                FROM APPOINTMENT AS a
                INNER JOIN STUDENT AS s ON a.Student_ID=s.Student_ID
                INNER JOIN TUTOR AS t ON a.Tutor_ID=t.Tutor_ID
                INNER JOIN LOCATION AS l ON a.Location_ID=l.Location_ID
                ORDER BY a.Date, a.TimeSlot
            """, conn)
        st.dataframe(data, use_container_width=True, hide_index=True)
    with edit_tab:
        with connect() as conn:
            data = pd.read_sql_query(
                "SELECT * FROM APPOINTMENT ORDER BY Date, TimeSlot", conn
            )
            students = pd.read_sql_query(
                "SELECT Student_ID FROM STUDENT ORDER BY Student_ID", conn
            )
            tutors = pd.read_sql_query(
                "SELECT Tutor_ID FROM TUTOR ORDER BY Tutor_ID", conn
            )
            locations = pd.read_sql_query(
                "SELECT Location_ID FROM LOCATION ORDER BY Location_ID", conn
            )
        if len(data) == 0:
            st.info("There are no appointments.")
        else:
            selected = st.selectbox(
                "Choose Appointment ID", data["Appointment_ID"]
            )
            current = data[data["Appointment_ID"] == selected].iloc[0]
            with st.form("edit_appointment"):
                student_id = st.selectbox(
                    "Student", students["Student_ID"],
                    index=students["Student_ID"].tolist().index(current["Student_ID"])
                )
                tutor_id = st.selectbox(
                    "Tutor", tutors["Tutor_ID"],
                    index=tutors["Tutor_ID"].tolist().index(current["Tutor_ID"])
                )
                location_id = st.selectbox(
                    "Location", locations["Location_ID"],
                    index=locations["Location_ID"].tolist().index(current["Location_ID"])
                )
                appointment_date = st.date_input(
                    "Date", value=date.fromisoformat(current["Date"])
                )
                old_time = current["TimeSlot"]
                choices = time_slots.copy()
                if old_time not in choices:
                    choices.append(old_time)
                time_choice = st.selectbox(
                    "Time Slot", choices, index=choices.index(old_time)
                )
                statuses = ["Scheduled", "Pending", "Completed", "Cancelled"]
                status = st.selectbox(
                    "Status", statuses, index=statuses.index(current["Status"])
                )
                submitted = st.form_submit_button("Save Changes")
            if submitted:
                with connect() as conn:
                    conflict = None
                    if status in ["Scheduled", "Pending"]:
                        conflict = conn.execute("""
                            SELECT Appointment_ID
                            FROM APPOINTMENT
                            WHERE Tutor_ID=? AND Date=? AND TimeSlot=?
                            AND Status IN ('Scheduled', 'Pending')
                            AND Appointment_ID != ?
                        """, (
                            int(tutor_id), str(appointment_date), time_choice,
                            int(selected)
                        )).fetchone()
                    if conflict:
                        st.error("This tutor already has an appointment at that time.")
                    else:
                        conn.execute("""
                            UPDATE APPOINTMENT
                            SET Student_ID=?, Tutor_ID=?, Location_ID=?,
                                Date=?, TimeSlot=?, Status=?
                            WHERE Appointment_ID=?
                        """, (
                            int(student_id), int(tutor_id), int(location_id),
                            str(appointment_date), time_choice, status, int(selected)
                        ))
                        st.success("Appointment updated.")
                        st.rerun()
def show_tutor_performance():
    st.header("Tutor Performance")
    st.subheader("Submit a Tutor Rating")
    with connect() as conn:
        appointments = pd.read_sql_query("""
            SELECT A.Appointment_ID, A.Date, A.Status,
                   S.First_Name || ' ' || S.Last_Name AS Student,
                   T.First_Name || ' ' || T.Last_Name AS Tutor
            FROM APPOINTMENT AS A
            INNER JOIN STUDENT AS S ON A.Student_ID = S.Student_ID
            INNER JOIN TUTOR AS T ON A.Tutor_ID = T.Tutor_ID
            WHERE A.Appointment_ID NOT IN (
                SELECT Appointment_ID FROM TUTOR_PERFORMANCE
            )
            ORDER BY A.Date, A.Appointment_ID
        """, conn)
    if len(appointments) == 0:
        st.info("There are no appointments available for a new rating.")
    else:
        appointment_choices = []
        for i in range(len(appointments)):
            appointment_choices.append(
                str(appointments.iloc[i]["Appointment_ID"]) + " - " +
                appointments.iloc[i]["Tutor"] + " with " +
                appointments.iloc[i]["Student"] + " (" +
                appointments.iloc[i]["Date"] + ", " +
                appointments.iloc[i]["Status"] + ")"
            )
        with st.form("submit_tutor_rating"):
            appointment_choice = st.selectbox("Choose Appointment", appointment_choices)
            star_rating = st.slider("Star Rating", min_value=1, max_value=5, value=5)
            improvement_percentage = st.slider(
                "How much did the student improve? (%)",
                min_value=0, max_value=100, value=50
            )
            review_date = st.date_input("Review Date", value=date.today())
            submitted = st.form_submit_button("Submit Rating")
        if submitted:
            appointment_id = appointments.iloc[
                appointment_choices.index(appointment_choice)
            ]["Appointment_ID"]
            try:
                with connect() as conn:
                    conn.execute("""
                        INSERT INTO TUTOR_PERFORMANCE
                        (Appointment_ID, Star_Rating, Improvement_Percentage, Review_Date)
                        VALUES (?, ?, ?, ?)
                    """, (
                        int(appointment_id), int(star_rating),
                        int(improvement_percentage), str(review_date)
                    ))
                st.success("Rating submitted!")
                st.rerun()
            except sqlite3.IntegrityError:
                st.error("This appointment has already been rated.")
    st.subheader("Overall Tutor Averages")
    with connect() as conn:
        average_data = pd.read_sql_query("""
            SELECT T.Tutor_ID, T.First_Name, T.Last_Name,
                   COUNT(P.Performance_ID) AS Total_Ratings,
                   ROUND(AVG(P.Star_Rating), 2) AS Average_Star_Rating,
                   ROUND(AVG(P.Improvement_Percentage), 1) AS Average_Improvement
            FROM TUTOR AS T
            LEFT JOIN APPOINTMENT AS A ON T.Tutor_ID = A.Tutor_ID
            LEFT JOIN TUTOR_PERFORMANCE AS P ON A.Appointment_ID = P.Appointment_ID
            GROUP BY T.Tutor_ID, T.First_Name, T.Last_Name
            ORDER BY T.Last_Name, T.First_Name
        """, conn)
        all_ratings = pd.read_sql_query("""
            SELECT P.Performance_ID, P.Appointment_ID,
                   T.First_Name || ' ' || T.Last_Name AS Tutor,
                   P.Star_Rating, P.Improvement_Percentage, P.Review_Date
            FROM TUTOR_PERFORMANCE AS P
            INNER JOIN APPOINTMENT AS A ON P.Appointment_ID = A.Appointment_ID
            INNER JOIN TUTOR AS T ON A.Tutor_ID = T.Tutor_ID
            ORDER BY P.Performance_ID
        """, conn)
    st.dataframe(average_data, use_container_width=True, hide_index=True)
    st.subheader("All Ratings")
    st.dataframe(all_ratings, use_container_width=True, hide_index=True)
def show_reports():
    st.header("Activity Reports")
    with connect() as conn:
        first_date = conn.execute(
            "SELECT MIN(Date) FROM APPOINTMENT"
        ).fetchone()[0]
        last_date = conn.execute(
            "SELECT MAX(Date) FROM APPOINTMENT"
        ).fetchone()[0]
    if first_date is None:
        st.info("There are no appointments to report.")
        return
    start_date = st.date_input("Start Date", date.fromisoformat(first_date))
    end_date = st.date_input("End Date", date.fromisoformat(last_date))
    status_choice = st.selectbox(
        "Status", ["All", "Scheduled", "Pending", "Completed", "Cancelled"]
    )
    if start_date > end_date:
        st.error("Start date must be before end date.")
        return
    with connect() as conn:
        if status_choice == "All":
            status_sql = ""
            values = (str(start_date), str(end_date))
        else:
            status_sql = " AND a.Status = ?"
            values = (str(start_date), str(end_date), status_choice)
        appointment_data = pd.read_sql_query("""
            SELECT
                a.Appointment_ID, a.Date, a.TimeSlot, a.Status,
                s.First_Name || ' ' || s.Last_Name AS Student,
                t.First_Name || ' ' || t.Last_Name AS Tutor
            FROM APPOINTMENT AS a
            INNER JOIN STUDENT AS s ON a.Student_ID=s.Student_ID
            INNER JOIN TUTOR AS t ON a.Tutor_ID=t.Tutor_ID
            WHERE a.Date BETWEEN ? AND ?
        """ + status_sql + " ORDER BY a.Date, a.TimeSlot", conn, params=values)
        tutor_data = pd.read_sql_query("""
            SELECT
                t.First_Name || ' ' || t.Last_Name AS Tutor,
                COUNT(a.Appointment_ID) AS Total_Appointments
            FROM TUTOR AS t
            LEFT JOIN APPOINTMENT AS a
                ON t.Tutor_ID=a.Tutor_ID
                AND a.Date BETWEEN ? AND ?
                AND (? = 'All' OR a.Status = ?)
            GROUP BY t.Tutor_ID
            ORDER BY Total_Appointments DESC
        """, conn, params=(
            str(start_date), str(end_date), status_choice, status_choice
        ))
        specialty_data = pd.read_sql_query("""
            SELECT
                ts.Specialty,
                COUNT(a.Appointment_ID) AS Total_Appointments
            FROM TUTOR_SPECIALTY AS ts
            LEFT JOIN APPOINTMENT AS a
                ON ts.Tutor_ID=a.Tutor_ID
                AND a.Date BETWEEN ? AND ?
                AND (? = 'All' OR a.Status = ?)
            GROUP BY ts.Specialty
            ORDER BY Total_Appointments DESC
        """, conn, params=(
            str(start_date), str(end_date), status_choice, status_choice
        ))
        date_data = pd.read_sql_query("""
            SELECT Date, COUNT(*) AS Total_Appointments
            FROM APPOINTMENT
            WHERE Date BETWEEN ? AND ?
            """ + (
                "" if status_choice == "All" else " AND Status = ?"
            ) + """
            GROUP BY Date
            ORDER BY Date
        """, conn, params=values)
    st.metric("Appointments in Selected Period", len(appointment_data))
    tutor_tab, specialty_tab, date_tab = st.tabs([
        "By Tutor", "By Specialty", "By Date"
    ])
    with tutor_tab:
        st.dataframe(tutor_data, use_container_width=True, hide_index=True)
        st.bar_chart(tutor_data.set_index("Tutor"))
    with specialty_tab:
        st.dataframe(specialty_data, use_container_width=True, hide_index=True)
        st.bar_chart(specialty_data.set_index("Specialty"))
    with date_tab:
        st.dataframe(date_data, use_container_width=True, hide_index=True)
        if len(date_data) > 0:
            st.line_chart(date_data.set_index("Date"))
    st.subheader("Appointment Details")
    st.dataframe(appointment_data, use_container_width=True, hide_index=True)
    st.download_button(
        "Download Report as CSV",
        appointment_data.to_csv(index=False),
        "tutoring_center_report.csv",
        "text/csv"
    )
initialize()
populate_database()
st.title("Tutoring Center Management System")
st.caption("A tutoring center database application using Python, SQLite, and Streamlit.")
st.sidebar.title("Main Menu")
page = st.sidebar.radio(
    "Choose a section",
    ["Dashboard", "Students", "Tutors", "Appointments", "Tutor Performance", "Activity Reports"]
)
if page == "Dashboard":
    show_dashboard()
elif page == "Students":
    show_students()
elif page == "Tutors":
    show_tutors()
elif page == "Appointments":
    show_appointments()
elif page == "Tutor Performance":
    show_tutor_performance()
elif page == "Activity Reports":
    show_reports()