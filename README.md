# Student Management System - Programming Practice Project

## 1. Project Overview

This project is a collection of Python and Java programming exercises related to student data, file handling, object-oriented programming, decorators, logging, regular expressions, arrays, and CSV/JSON data storage.

The repository does **not** contain a complete graphical or web-based Student Management System. Its implemented student-related data includes a CSV file with names, ages, and marks, and a JSON record containing a student's name, age, mark, and skills. The Python and Java files are mostly practice examples; many sections of the Python source files are commented out.

The currently active Python entry point in `vi.py` demonstrates a login-required decorator for banking-style operations. The Java program demonstrates removal of duplicate values from an integer array.

## 2. Features

Features present in the source code and data files:

- Student sample data stored in CSV format.
- A student record stored in JSON format.
- CSV reading and writing examples for student records.
- JSON reading and writing examples for a student record.
- Logger configuration examples for application events.
- Regular expression filtering with `\w`.
- Python decorator demonstration for login-protected functions.
- Python examples for lists, sorting, lambdas, classes, inheritance, and file handling.
- Java array input and duplicate removal.
- Console output for practice operations.
- Log files recording application-level and database-style events.

> Features such as CRUD operations, authentication, database connections, mark validation, and report generation are not present in the active implementation.

## 3. Technologies Used

- Python 3
- Java (JDK)
- CSV module
- JSON module
- Python `logging` module
- Python `re` module
- Java `Scanner`
- Standard terminal/console

No third-party packages are required to run the active code shown in this project.

## 4. Project Folder Structure

```text
D:\50Arrays\
|-- Array1.java
|-- Array1.class
|-- Social.py
|-- vi.py
|-- students.csv
|-- users.csv
|-- student.log
|-- database.log
|-- content.txt
|-- CHROMAVERDICT_Sample_Data.xlsx
|-- Fig8_Environmental_Monitoring.png
|-- Fig9_Correlation_Matrix.png
|-- Fig10_Image_Preprocessing.png
|-- Fig11_Data_Transmission_Workflow_IEEE.png
|-- filehandle\
|   `-- file.json
`-- RegularExprsiiion\
    `-- vi.py
```

### Main Source Files

- `vi.py` - Contains the active login decorator demonstration and several commented Python examples.
- `Social.py` - Contains mostly commented-out Python learning examples.
- `Array1.java` - Reads an integer array and removes duplicate values.
- `RegularExprsiiion\vi.py` - Demonstrates regular expression word-character filtering.

### Data and Log Files

- `students.csv` - Sample student Name, Age, and Mark data.
- `users.csv` - Exported user-style data.
- `filehandle\file.json` - Student record containing name, age, mark, and skills.
- `student.log` - Python logging output for a sample student application.
- `database.log` - Python logging output for sample database/payment events.

## 5. Installation Instructions

### Prerequisites

Install the following tools:

- Python 3.8 or later
- JDK 8 or later

Verify the installations:

```powershell
python --version
java -version
javac -version
```

### Download or Navigate to the Project

If the project is already available locally, open PowerShell and navigate to it:

```powershell
cd D:\50Arrays
```

For a Git repository, clone it and enter the project directory:

```powershell
git clone <repository-url>
cd <repository-folder>
```

The active scripts use Python standard-library modules or Java standard libraries. No `requirements.txt`, virtual environment, or dependency installation is required.

## 6. Configuration

No application configuration file or environment variable setup is implemented.

The JSON file can be opened directly from:

```text
filehandle\file.json
```

The CSV file can be opened directly from:

```text
students.csv
```

Python logging examples write to these files:

```text
student.log
database.log
```

These paths are relative in the Python examples, so run the scripts from the project directory if file logging or file reading is enabled.

## 7. How to Run the Project

### Run the Main Python Example

The active code in `vi.py` prints banking-style operation results:

```powershell
$env:PYTHONIOENCODING = "utf-8"
python vi.py
```

Example output:

```text
Your balance is ₹10,000
Deposit successful
Withdrawal successful
Money transferred successfully
Displaying transaction history
```

### Run the Regular Expression Example

```powershell
python RegularExprsiiion\vi.py
```

The script removes characters that do not match `\w` and prints:

```text
Python_123
```

### Run the Java Array Example

Compile and run `Array1.java`:

```powershell
javac Array1.java
java Array1
```

Enter the array length, followed by the array values. For example:

```text
5
1 2 1 3 2
```

The remaining implementation prints the unique values first and then unused integer-array positions as `0` values.

### Run the Python Practice File

`Social.py` currently contains no active executable statements because its code is commented out. Running it produces no console output:

```powershell
python Social.py
```

## 8. Usage Examples

### View Student CSV Data

`students.csv` contains:

```csv
Name,Age,Mark
Santhiya,32,90
Joshitha,5,95
Kumar,25,85
```

The data can be read using Python's CSV module:

```python
import csv

with open("students.csv", "r", newline="") as file:
    for row in csv.reader(file):
        print(row)
```

### View Student JSON Data

```python
import json

with open("filehandle/file.json", "r") as file:
    student = json.load(file)

print(student["name"])
print(student["skills"])
```

### Run a Java Duplicate-Removal Example

```text
Input:
5
4 1 4 2 1

Result:
4 1 2 0 0
```

## 9. Database Structure

This project does not use a database engine or database library. It uses flat files for sample persistence.

### `students.csv`

| Column | Data Type | Description |
|---|---|---|
| Name | Text | Student name |
| Age | Integer | Student age |
| Mark | Integer | Student mark |

### `filehandle/file.json`

| Field | Data Type | Description |
|---|---|---|
| name | String | Student name |
| age | Integer | Student age |
| mark | Integer | Student mark |
| skills | Array of Strings | Student skills |

Example JSON structure:

```json
{
  "name": "Santhiya",
  "age": 32,
  "mark": 90,
  "skills": [
    "Python",
    "AWS",
    "Docker"
  ]
}
```

## 10. Error Handling

The repository implements or demonstrates the following error-handling patterns:

- A commented-out `try/except FileNotFoundError` block in `Social.py` handles a missing `sales.csv` file.
- A commented-out CSV parsing example separates valid numeric values from invalid or missing values.
- The Java calculator example, when uncommented, prevents division by zero.
- The Java array implementation relies on valid numeric input and a valid array length.
- Python logging examples record `INFO`, `DEBUG`, `WARNING`, `ERROR`, and `CRITICAL` events.
- The active login decorator in `vi.py` uses a fixed `l1 = True` login state and does not implement authentication failures.

The project does not currently provide a centralized exception handler, input-validation framework, or database error manager.

## 11. Future Enhancements

The following are proposed improvements and are not yet implemented:

- Add a menu-driven Student Management System.
- Implement add, view, search, update, and delete operations for students.
- Replace CSV/JSON-only storage with SQLite or another database.
- Add input validation for names, ages, marks, and course fields.
- Add user authentication and role-based access.
- Create unit tests for student operations and file handling.
- Add a graphical or web-based user interface.
- Add report generation and mark result calculation.
- Replace hard-coded logging messages with application event logging.
- Add a `requirements.txt` or a project-specific dependency manifest if external libraries are introduced.

## 12. Author

Author information is not specified in the source files.
