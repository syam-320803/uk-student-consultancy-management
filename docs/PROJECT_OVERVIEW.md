# Project Overview

## Business problem
A consultancy office may track student profiles, trainer allocations, course progress, vacancies and interviews across separate spreadsheets, emails and calendars. This portal provides a shared place to manage those workflows.

## User roles
- Admin: full system administration and reporting.
- HR / Recruitment: vacancy and interview workflows.
- Trainer: assigned courses, sessions and learning notes.
- Student: own course, session and interview information.

The starter app includes login protection for pages, but role-specific access checks still need to be implemented before real office use.

## Core modules
1. Student directory
2. Trainer directory
3. Courses and sectors
4. Training sessions and meeting links
5. Vacancy board
6. Interview bookings and outcomes
7. Management dashboard
8. Django admin

## Suggested future enhancements
- Enrollment model for many-to-many student/course relationships.
- Language model and multi-language support.
- Attendance records per student/session.
- Interview slot model with atomic booking and unique constraints.
- Student notes with visibility rules.
- Email reminders and calendar invitations.
- Microsoft Teams / Zoom / Google Meet provider integration.
- CSV and PDF reports.
- Audit trail for changes to student and interview records.
- Automated tests and deployment pipeline.
