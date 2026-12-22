# Student Grader — Core OOP & SQLite Layer

This repository contains my core implementation (`models.py` and `database.py`) for a 3-member **Student Examination and Grade Management System** academic project.

## What’s Included Here

* **`models.py`** — Object-oriented domain classes:
  * `Person` and `Student(Person)` (inheritance & overridden `get_Details()`)
  * `Subject` and `Exam`
  * `Result` (encapsulated `_Marks_Obtained` with validation in `set_Marks()`, `get_Marks()`, and `get_Percentage()`)
* **`database.py`** — SQLite persistence layer (`students.db`):
  * 4 relational tables (`Students`, `Subjects`, `Exams`, `Results`) with `UNIQUE` and `FOREIGN KEY` constraints
  * Parameterized CRUD functions (`add_Student`, `add_Subject`, `add_Exam`, `add_Marks`, `get_Student_Results`, `update_Marks`, `update_Student`, `delete_Marks`, `delete_Student`, etc.)

## Full Team Application
The complete 3-member console application (combining my data/model layer with teammates' grading, reporting, file export, and CLI modules) is attached under **Releases**.
