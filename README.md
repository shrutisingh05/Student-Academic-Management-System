# Student Academic Performance & Management System

## Project Overview

The Student Academic Performance & Management System is a database-driven application designed to help educational institutions manage student academic information and monitor academic performance.

The system centralizes student records, departments, faculty, courses, enrollments, attendance, assessments, and marks into a structured relational database.

In addition to basic CRUD operations, the system provides academic analysis to help identify students with low attendance, poor academic performance, and declining academic trends.

## Real-World Problem

Educational institutions often maintain student information, attendance, marks, and course records across different files or systems.

This makes it difficult for faculty and administrators to:

- Retrieve student information quickly.
- Monitor attendance.
- Analyze academic performance.
- Identify students who are struggling.
- Detect declining academic performance.
- Generate useful academic reports.

The proposed system addresses this problem by centralizing academic information in a relational database and providing structured SQL-based retrieval and analysis.

## Main Objectives

1. Manage student records.
2. Manage departments and faculty.
3. Manage courses.
4. Manage student course enrollment.
5. Record and monitor attendance.
6. Manage assessments and marks.
7. Analyze student academic performance.
8. Identify students requiring academic intervention.
9. Generate academic reports.
10. Maintain data integrity using relational database constraints.

## Technology Stack

- Python 3
- MySQL 8
- mysql-connector-python
- SQL
- Git
- VS Code

## Main Modules

- Student Management
- Department Management
- Faculty Management
- Course Management
- Enrollment Management
- Attendance Management
- Assessment Management
- Marks Management
- Academic Performance Analysis
- Reporting

## Project Architecture

```text
Python Application
        |
        v
Service / Business Logic
        |
        v
SQL Queries
        |
        v
MySQL Database
        |
        +---- Students
        +---- Departments
        +---- Faculty
        +---- Courses
        +---- Enrollments
        +---- Attendance
        +---- Assessments
        +---- Marks

 Git and Github setup completed.
        