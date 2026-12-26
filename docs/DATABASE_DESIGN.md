# Database Design

## Current entities
- User: Django authentication account.
- Trainer: trainer profile linked one-to-one to User.
- Course: course, sector and optional trainer.
- Student: student profile linked one-to-one to User, with optional course and trainer.
- TrainingSession: scheduled course session with trainer and meeting link.
- Vacancy: company job opening.
- InterviewBooking: student interview against a vacancy.
- OfficeNote: internal note optionally linked to a student.

## Relationship summary
- User 1 — 1 Student
- User 1 — 1 Trainer
- Trainer 1 — many Courses
- Course 1 — many Students (starter implementation)
- Trainer 1 — many Students
- Course 1 — many TrainingSessions
- Student 1 — many InterviewBookings
- Vacancy 1 — many InterviewBookings

## Production design improvement
For a student who can enrol in multiple courses, replace Student.course with an Enrollment model linking Student and Course. Use a separate InterviewSlot model to represent available slots, then reserve each slot transactionally to prevent double booking.
