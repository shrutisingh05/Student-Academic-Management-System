# Business Rules

## Student Rules

### BR-01
Every student must have a unique student ID.

### BR-02
Every student must have a unique roll number within the applicable academic context.

### BR-03
Student email addresses should be unique.

### BR-04
Required student information cannot be NULL.

---

## Department Rules

### BR-05
Each department must have a unique department code.

### BR-06
A department cannot be removed if active academic records depend on it unless the system provides an appropriate deactivation mechanism.

---

## Faculty Rules

### BR-07
Each faculty member must have a unique faculty ID.

### BR-08
A faculty member belongs to a department.

---

## Course Rules

### BR-09
Each course must have a unique course code.

### BR-10
Every course belongs to a department.

### BR-11
A course must have a defined credit value.

---

## Enrollment Rules

### BR-12
A student can enroll in multiple courses.

### BR-13
A course can have multiple students.

### BR-14
A student cannot have duplicate enrollment in the same course during the same academic term.

---

## Attendance Rules

### BR-15
Classes attended cannot be greater than classes conducted.

### BR-16
Attendance percentage shall be calculated from attendance data rather than manually entered wherever possible.

### BR-17
The institution shall define the attendance warning threshold.

Initial project threshold:

75%.

---

## Assessment Rules

### BR-18
Every assessment belongs to a course.

### BR-19
An assessment must have a maximum mark value greater than zero.

---

## Marks Rules

### BR-20
Marks obtained cannot be negative.

### BR-21
Marks obtained cannot exceed the maximum marks of the assessment.

### BR-22
A student can receive marks only for an assessment associated with a course in which the student is enrolled.

---

## Performance Rules

### BR-23
Student performance shall be calculated from academic records.

### BR-24
Students meeting defined attendance and academic-performance risk conditions shall be classified as requiring attention.

### BR-25
Performance analysis should use historical academic records where sufficient data is available.