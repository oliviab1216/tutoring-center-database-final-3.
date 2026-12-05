SELECT Appointment_ID, Student_ID, Tutor_ID, Date, TimeSlot, Status
FROM APPOINTMENT WHERE Status = 'Scheduled';

SELECT Appointment_ID, Date, TimeSlot, Status
FROM APPOINTMENT ORDER BY Date ASC, TimeSlot ASC;

SELECT COUNT(*) AS Total_Students
FROM STUDENT;

SELECT Status,
COUNT(*) AS Appointment_Count
FROM APPOINTMENT
GROUP BY Status
ORDER BY Appointment_Count DESC;

SELECT
    a.Appointment_ID,
    a.Date,
    a.TimeSlot,
    a.Status,
    s.First_Name || ' ' || s.Last_Name AS Student_Name
FROM APPOINTMENT AS a
INNER JOIN STUDENT AS s
    ON a.Student_ID = s.Student_ID
ORDER BY a.Date, a.TimeSlot;

SELECT
    a.Appointment_ID,
    a.Date,
    a.TimeSlot,
    a.Status,
    t.First_Name || ' ' || t.Last_Name AS Tutor_Name
FROM APPOINTMENT AS a
INNER JOIN TUTOR AS t
    ON a.Tutor_ID = t.Tutor_ID
ORDER BY t.Last_Name, a.Date, a.TimeSlot;

SELECT
    t.Tutor_ID,
    t.First_Name || ' ' || t.Last_Name AS Tutor_Name,
    COUNT(a.Appointment_ID) AS Total_Appointments
FROM TUTOR AS t
LEFT JOIN APPOINTMENT AS a
    ON t.Tutor_ID = a.Tutor_ID
GROUP BY t.Tutor_ID, t.First_Name, t.Last_Name
ORDER BY Total_Appointments DESC, Tutor_Name;

SELECT
    a.Appointment_ID,
    a.Date,
    a.TimeSlot,
    s.First_Name || ' ' || s.Last_Name AS Student_Name,
    t.First_Name || ' ' || t.Last_Name AS Tutor_Name,
    l.Location_Type
FROM APPOINTMENT AS a
INNER JOIN STUDENT AS s
    ON a.Student_ID = s.Student_ID
INNER JOIN TUTOR AS t
    ON a.Tutor_ID = t.Tutor_ID
INNER JOIN LOCATION AS l
    ON a.Location_ID = l.Location_ID
ORDER BY a.Date, a.TimeSlot;

SELECT
    AVG(Star_Rating) AS Average_Star_Rating
FROM TUTOR_PERFORMANCE;

SELECT
    t.Tutor_ID,
    t.First_Name || ' ' || t.Last_Name AS Tutor_Name,
    SUM(tp.Improvement_Percentage) AS Total_Improvement_Percentage
FROM TUTOR AS t
INNER JOIN APPOINTMENT AS a
    ON t.Tutor_ID = a.Tutor_ID
INNER JOIN TUTOR_PERFORMANCE AS tp
    ON a.Appointment_ID = tp.Appointment_ID
GROUP BY t.Tutor_ID, t.First_Name, t.Last_Name
ORDER BY Total_Improvement_Percentage DESC;

SELECT
    ts.Specialty,
    COUNT(a.Appointment_ID) AS Appointment_Count
FROM TUTOR_SPECIALTY AS ts
INNER JOIN APPOINTMENT AS a
    ON ts.Tutor_ID = a.Tutor_ID
GROUP BY ts.Specialty
ORDER BY Appointment_Count DESC, ts.Specialty;