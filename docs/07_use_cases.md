# Use Cases

## UC-01: Register Student

### Actor
Administrator

### Preconditions
Administrator is authorized to manage student records.

### Steps

1. Administrator selects Add Student.
2. System requests student information.
3. Administrator enters the information.
4. System validates the input.
5. System checks for duplicate identifiers.
6. System stores the student record.
7. System confirms successful registration.

### Result
A new student record is created.

---

# UC-02: Search Student

### Actor
Administrator / Faculty

### Steps

1. User selects Search Student.
2. User provides a search value.
3. System executes a parameterized SQL query.
4. System retrieves matching records.
5. System displays the results.

### Result
Matching student records are displayed.

---

# UC-03: Enroll Student

### Actor
Administrator

### Steps

1. Administrator selects a student.
2. Administrator selects a course.
3. Administrator selects the academic term.
4. System checks whether the student is already enrolled.
5. System creates the enrollment record.

### Result
Student is enrolled in the selected course.

---

# UC-04: Record Attendance

### Actor
Faculty

### Steps

1. Faculty selects a course.
2. System displays enrolled students.
3. Faculty records attendance.
4. System validates attendance information.
5. System stores attendance.
6. System calculates attendance percentage when required.

### Result
Student attendance is recorded.

---

# UC-05: Record Marks

### Actor
Faculty

### Steps

1. Faculty selects a course.
2. Faculty selects an assessment.
3. Faculty selects the student.
4. Faculty enters marks.
5. System validates marks.
6. System stores marks.

### Result
Student assessment marks are recorded.

---

# UC-06: Identify At-Risk Students

### Actor
Faculty / Administrator

### Steps

1. User requests academic risk analysis.
2. System retrieves attendance data.
3. System retrieves academic performance data.
4. System combines related records using SQL joins and aggregation.
5. System applies defined risk rules.
6. System displays students requiring attention.

### Result
The system produces an academic risk report.

---

# UC-07: View Student Performance

### Actor
Student / Faculty / Administrator

### Steps

1. User selects a student.
2. System retrieves relevant academic records.
3. System calculates or retrieves performance indicators.
4. System displays academic performance.

### Result
The student's academic performance is displayed.