import sqlite3

def get_Connection():
    return sqlite3.connect("students.db")
    
def db():
    connection = get_Connection()
    cursor     = connection.cursor()
    
    cursor.execute(""" CREATE TABLE IF NOT EXISTS Students
    (
            ID            INTEGER PRIMARY KEY AUTOINCREMENT,
            Name          TEXT NOT NULL,
            Roll_Number   TEXT UNIQUE NOT NULL,
            Email         TEXT,
            Branch        TEXT,
            Studying_Year INTEGER
    );
    """)
    
    cursor.execute(""" CREATE TABLE IF NOT EXISTS Subjects
    (
           ID            INTEGER PRIMARY KEY AUTOINCREMENT,
           Code          TEXT UNIQUE NOT NULL,
           Course        TEXT NOT NULL,
           Max_Marks     INTEGER DEFAULT 100
    )
    """)
    
    cursor.execute(""" CREATE TABLE IF NOT EXISTS Exams
    (
            ID            INTEGER PRIMARY KEY AUTOINCREMENT,
            Course        TEXt NOT NULL,
            Code          TEXT NOT NULL, 
            Exam_Way      TEXT NOT NULL,
            Date          TEXT NOT NULL,
            Target_Year   INTEGER NOT NULL
    );    
    """)
    
    cursor.execute(""" CREATE TABLE IF NOT EXISTS Results
    (
            ID              INTEGER PRIMARY KEY AUTOINCREMENT,
            Roll_Number     TEXT NOT NULL,
            Code            TEXT NOT NULL, 
            Marks_Obtained  REAL NOT NULL,
            Grade           TEXT,
            FOREIGN KEY (Roll_Number) REFERENCES Students(Roll_Number),
            FOREIGN KEY (Code) REFERENCES Subjects(Code),
            UNIQUE(Roll_Number , Code)
    )
    """)
    
    connection.commit()
    connection.close()
    
def add_Student(Name, Roll_Number, Email, Branch, Studying_Year):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("""INSERT INTO Students (Name, Roll_Number, Email, Branch, Studying_Year)VALUES (?, ?, ?, ?, ?)""", (Name, Roll_Number, Email, Branch, Studying_Year))

    connection.commit()
    connection.close()
    
def add_Subject(Code , Course , Max_Marks = 100):
    connection = get_Connection()
    cursor     = connection.cursor()
    
    cursor.execute("""INSERT INTO Subjects (Code, Course, Max_Marks) VALUES (?, ?, ?)""", (Code, Course, Max_Marks))
    
    connection.commit()
    connection.close()
    
def add_Exam(Course ,Code , Exam_Way, Date , Target_Year ):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("""INSERT INTO Exams (Course, Code, Exam_Way, Date, Target_Year)VALUES (?, ?, ?, ?, ?)""", (Course, Code, Exam_Way, Date, Target_Year))

    connection.commit()
    connection.close()
    
def add_Marks(Roll_Number, Code, Marks_Obtained, Grade):
    connection = get_Connection()
    cursor     = connection.cursor()
    
    cursor.execute("""INSERT INTO Results (Roll_Number, Code, Marks_Obtained, Grade) VALUES (?, ?, ?, ?)""", (Roll_Number, Code, Marks_Obtained, Grade))
    
    connection.commit()
    connection.close()
    
def get_Student_Results(Roll_Number):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("SELECT * FROM Results WHERE Roll_Number = ?", (Roll_Number,))
    data = cursor.fetchall()

    connection.close()
    return data
    
def get_Complete_Students():
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("SELECT * FROM Students")
    data = cursor.fetchall()

    connection.close()
    return data

def get_Subjects_Max_Marks():
    """Returns {Code: Max_Marks} for all subjects."""
    conn = get_Connection()
    cur  = conn.cursor()
    cur.execute("SELECT Code, Max_Marks FROM Subjects")
    data = cur.fetchall()
    conn.close()
    return {code: mx for code, mx in data}

def update_Marks(Roll_Number, Code, Marks_Obtained, Grade):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("""
        UPDATE Results 
        SET Marks_Obtained = ?, Grade = ? 
        WHERE Roll_Number = ? AND Code = ?
    """, (Marks_Obtained, Grade, Roll_Number, Code))

    connection.commit()
    connection.close()

def update_Student(Roll_Number, Name, Email, Branch, Studying_Year):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("""
        UPDATE Students 
        SET Name = ?, Email = ?, Branch = ?, Studying_Year = ? 
        WHERE Roll_Number = ?
    """, (Name, Email, Branch, Studying_Year, Roll_Number))

    connection.commit()
    connection.close()

def delete_Marks(Roll_Number, Code):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("""
        DELETE FROM Results 
        WHERE Roll_Number = ? AND Code = ?
    """, (Roll_Number, Code))

    connection.commit()
    connection.close()

def delete_Student(Roll_Number):
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("DELETE FROM Results WHERE Roll_Number = ?", (Roll_Number,))
    cursor.execute("DELETE FROM Students WHERE Roll_Number = ?", (Roll_Number,))

    connection.commit()
    connection.close()

def get_Complete_Subjects():
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("SELECT Code, Course, Max_Marks FROM Subjects")
    data = cursor.fetchall()

    connection.close()
    return data

def get_Complete_Exams():
    connection = get_Connection()
    cursor     = connection.cursor()

    cursor.execute("SELECT Course, Code, Exam_Way, Date, Target_Year FROM Exams")
    data = cursor.fetchall()

    connection.close()
    return data

