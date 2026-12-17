### Application Description:

The Study Tracker API allows students to record study sessions for their college courses, create weekly study goals, and monitor their academic progress. It also provides course browsing for students and administratic functionality for managing the course catalog.

## API Versioning

Base URL: https://studytracker.com/api/v1
Versioning Strategy: URL Versioning
Why It Matters: Changes to the API can break existing applications. Versioning allows multiple versions to exist while developers migrate their applications from one version to the next.

Section 1 — Resources
List the resources your API will manage. Suggested: Students, Courses, Study Sessions, Goals.

| Resource       | Key Attributes                                                     |
| -------------- | ------------------------------------------------------------------ |
| Students       | student_id, name, email, created_at                                |
| Courses        | course_id, course_name, course_description, instructor, created_at |
| Study Sessions | session_id, student_id, course_id, duration_minutes, notes, date   |
| Goals          | goal_id, student_id, course_id, target_hours_per_week              |

Resource Key Attributes
Section 2 — Relationships
Describe how your resources relate to each other:

Student ↔ Course: Many-to-Many: One student can enroll in many courses and a course can have many students.
Student ↔ Study Session: One-to-Many: One student can have many study sessions, but each study session can only belong to one student.
Course ↔ Study Session: One-to-Many: A course can have many study sessions but each study session belongs to one course.
Course ↔ Goal: One-to-Many: A course can have many goals, but a goal can only belong to one course
Student ↔ Goal: One-to-Many: A student can have many study goals but each study goal only belongs to one student.

Section 3 — Endpoints
Design at least:

Full CRUD for study_sessions (5 endpoints)
3+ endpoints for related resources
1+ filtering endpoint
Method URI Description Auth Required?

## Study Sessions

| Method | URI                            | Description                                                        | Auth Required |
| ------ | ------------------------------ | ------------------------------------------------------------------ | ------------- |
| GET    | /study_sessions                | Retrieve all study sessions belonging to the authenticated student | YES           |
| GET    | /study_sessions/{session_id}   | Retrieve a specific study session by ID                            | YES           |
| POST   | /study_sessions                | Create a new study session                                         | YES           |
| PUT    | /study_sessions/{session_id}   | Update an existing study session                                   | YES           |
| DELETE | /study_sessions/{session_id}   | Delete an existing study session                                   | YES           |
| GET    | /study_sessions?course_id={id} | Retrieve study sessions associated with a specific course          | YES           |

## Students

| Method | URI            | Description                              | Auth Required |
| ------ | -------------- | ---------------------------------------- | ------------- |
| GET    | /students      | Retrieve all registered students         | YES           |
| GET    | /students/{id} | Retrieve a specific student by ID        | YES           |
| POST   | /students      | Create a new student account             | NO            |
| PUT    | /students/{id} | Update an existing student's information | YES           |
| DELETE | /students/{id} | Delete a student account                 | YES           |

## Courses

| Method | URI           | Description                      | Auth Required |
| ------ | ------------- | -------------------------------- | ------------- |
| GET    | /courses      | Retrieve all available courses   | NO            |
| GET    | /courses/{id} | Retrieve a specific course by ID | NO            |
| POST   | /courses      | Create a new course              | YES           |
| PUT    | /courses/{id} | Update an existing course        | YES           |
| DELETE | /courses/{id} | Delete a course                  | YES           |

## Goals

| Method | URI         | Description                                               | Auth Required |
| ------ | ----------- | --------------------------------------------------------- | ------------- |
| GET    | /goals      | Retrieve all goals belonging to the authenticated student | YES           |
| GET    | /goals/{id} | Retrieve a specific goal by ID                            | YES           |
| POST   | /goals      | Create a new goal                                         | YES           |
| PUT    | /goals/{id} | Update an existing study goal                             | YES           |
| DELETE | /goals/{id} | Delete an existing study goal                             | YES           |

## Progress endpoint

| Method | URI                     | Description                                       | Auth Required |
| ------ | ----------------------- | ------------------------------------------------- | ------------- |
| GET    | /students/{id}/progress | Retrieve a student's study progress and summaries | YES           |

Section 4 — Request/Response Schemas
POST /students — Register a new student
Request body:
{
"name": "Bob Johnson", -> String
"email": "bob@email.com", -> String
"password": "examplepassword123" -> String
}
Success response (201):
{
"student_id": 22, -> Integer
"name": "Bob Johnson", -> String
"email": "bob@email.com", -> String
"created_at": "2026-12-13T08:30:00Z" -> Datetime (ISO 8601 string)
}

POST /courses — Create a new course
Request body:
{
"course_name": "Introduction to SQL", -> String
"course_description": "Introducing the fundamentals of SQL", -> String
"instructor": "Frank Jones", -> String
}
Success response (201):
{
"course_id": 32, -> Integer
"course_name": "Introduction to SQL", -> String
"course_description": "Intruducing the fundamentals of SQL", -> String
"instructor": "Frank Jones", -> String
"created_at": "2025-06-24T10:45:00Z", -> Datetime (ISO 8601 string)
}

POST /study_sessions — Create a new session
Request body:
{
"course_id": 34, -> Integer
"duration_minutes": 90, -> Integer
"notes": "Studied CRUD in SQLAlchemy", -> String
"date": "2025-07-15T10:30:00Z", -> Datetime (ISO 8601 string)
}
Success response (201):
{
"session_id": 56, -> Integer
"student_id": 22, -> Integer
"course_id": 34, -> Integer
"duration_minutes": 90, -> Integer
"notes": "Studied CRUD in SQLAlchemy", -> String
"date": "2025-07-15T10:30:00Z", -> Datetime (ISO 8601 string)
}
GET /students/{id}
Response (200):
{
"student_id": 22, -> Integer
"name": "Bob Johnson", -> String
"email": "bob@email.com", -> String
"created_at": "2026-12-13T08:30:00Z" -> Datetime (ISO 8601 string)
}

GET /study_sessions/{session_id}
Response (200):
{
"session_id": 56, -> Integer
"student_id": 22, -> Integer
"course_id": 34, -> Integer
"duration_minutes": 90, -> Integer
"notes": "Studied CRUD in SQLAlchemy", -> String
"date": "2025-07-15T10:30:00Z", -> Datetime (ISO 8601 string)
}

GET /students/{id}/progress
Response (200):
{
"total_study_time_minutes": 120, -> Integer
"number_of_study_sessions": 4, -> Integer
"number_of_courses_studied": 1, -> Integer
"progress_toward_weekly_goals": 95 -> Integer (Percentage)
}
Section 5 — Authentication
| Endpoint | Auth Required | Notes |
|----------|---------------|-------|
| GET /students | Auth Required | Administrators only; can view all student profiles |
| GET /students/{id} | Auth Required | Students can only view their own profile, Admins can view any profile |
| GET /study_sessions | Auth Required | Students can only view their own sessions |
| GET /study_sessions/{session_id} | Auth Required | Students can only view their own sessions |
| GET /courses | Public | Anyone can browse available courses|
| GET /courses/{id} | Public | Anyone can view course details |
| GET /goals | Auth Required | Students can only view their own goals |
| GET /goals/{id} | Auth Required | Students can only view their own goals |
| POST /students | Public | Anyone can register |
| POST /study_sessions | Auth Required | Students can only create study sessions for themselves |
| POST /courses | Auth Required | Admins Only |
| POST /goals | Auth Required | Students can only post their own goals |
| PUT /study_sessions/{session_id} | Auth Required | Students can only update their own sessions |
| PUT /students/{id} | Auth Required | Students can only update their own profile |
| PUT /courses/{id} | Auth Required | Admins Only |
| PUT /goals/{id} | Auth Required | Students can only update their own goals |
| DELETE /study_sessions/{session_id} | Auth Required | Students can only delete their own sessions |
| DELETE /students/{id} | Auth Required | Admins Only |
| DELETE /courses/{id} | Auth Required | Admins Only |
| DELETE /goals/{id} | Auth Required | Students can only delete their own goals |
| GET /students/{id}/progress | Auth Required | Students can only view their own progress |
| GET /study_sessions?course_id={id} | Auth Required | Students should be able to see their own matching sessions |

Auth method and rationale:

JWT was chosen because it provides a secure way to authenticate individual students and administrators. It also supports role based access control, allowing the API to restrict access to both administrative functions, and student-based functions.

Section 6 — Error Responses for POST /study_sessions
Status Code When it occurs
201 - Study session succesfully created
400 - Bad request; the request contains invalid or malformed data
401 - Unauthorized; the student is not authenticated or has provided an invalid token
403 - Unauthorized; The request was made by an unauthorized account
404 - Resource not found
422 - Unprocessable entry. The request data is properly formatted but fails validation
500 - Internal Server Error; an unexpected server-side error occured
