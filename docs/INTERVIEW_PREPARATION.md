# Internship Interview Preparation

## 60-second project explanation
I developed a UK Student Consultancy Management System using Python and Django. It helps a consultancy office manage students, trainers, courses, training sessions, vacancies and interview bookings in one place. I used Django models and ORM for database operations, Django views and URL routing for backend logic, and HTML, CSS, JavaScript and Bootstrap for the frontend. The dashboard displays counts such as total students, active students, trainers, open vacancies and interview outcomes.

## Common questions and short answers

### 1. What is Django?
Django is a high-level Python web framework used to build secure, maintainable web applications.

### 2. What is MVT?
MVT means Model, View and Template. Model handles data, View handles request logic, and Template displays the user interface.

### 3. What is ORM?
Object Relational Mapping lets us work with database records using Python classes and QuerySets.

### 4. What is the difference between get() and filter()?
get() returns one object and raises an exception if it does not find exactly one. filter() returns a QuerySet of matching records.

### 5. What are migrations?
makemigrations creates migration files from model changes; migrate applies those changes to the database.

### 6. How do you count active students?
Student.objects.filter(status="Active").count()

### 7. How do you search students?
Use QuerySet filters, for example Student.objects.filter(user__first_name__icontains="Sam").

### 8. How do you avoid double interview bookings?
Represent available slots separately and enforce a database uniqueness rule or transaction-safe reservation. A frontend check alone is not sufficient.

### 9. How do you protect pages?
Use Django authentication, permissions and role-based checks on every view. Hiding a menu link is not security.

### 10. What does JavaScript do in your project?
It supports frontend interactions, confirmations and dynamic behaviour. Backend validation remains in Django.

### 11. What is CSRF protection?
It helps protect POST forms against cross-site request forgery. Django templates should include {% csrf_token %} in POST forms.

### 12. What would you improve next?
I would add role-based permissions, attendance, email notifications, calendar integrations, automated tests and secure document uploads.

## Practical coding tasks
1. Create a Student model.
2. Add a student using ModelForm.
3. List students with select_related().
4. Search by name or email.
5. Count active students.
6. Filter vacancies by sector.
7. Create an interview booking form.
8. Validate that an interview time is in the future.
9. Add role-based permissions.
10. Write tests for student creation and booking conflicts.
