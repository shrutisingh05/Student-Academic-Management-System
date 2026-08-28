# Non-Functional Requirements

## 1. Performance

The system should retrieve commonly requested records efficiently.

Database indexes should be introduced where they provide meaningful performance benefits.

## 2. Security

The application shall use parameterized SQL queries to reduce the risk of SQL injection.

Sensitive configuration information such as database passwords shall not be hard-coded in source files.

## 3. Data Integrity

The database shall use appropriate constraints to maintain valid relationships between records.

These may include:

- Primary keys.
- Foreign keys.
- Unique constraints.
- NOT NULL constraints.
- CHECK constraints.

## 4. Reliability

The application should handle invalid input and database errors without crashing unexpectedly.

## 5. Scalability

The database design should support growth from hundreds of students to thousands of students without requiring fundamental redesign.

## 6. Maintainability

Python code shall be organized into separate modules for:

- Database connectivity.
- Data access.
- Business logic.
- Validation.
- Application interface.

## 7. Usability

The application should provide clear menus, understandable messages, and meaningful error messages.

## 8. Portability

The application should be designed so that it can run on common development environments supporting Python and MySQL.

## 9. Consistency

The system should maintain consistent academic information across related tables.

## 10. Auditability

Important academic operations should eventually be traceable through appropriate timestamps and, where required, user information.