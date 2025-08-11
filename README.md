# Employee Management System

A comprehensive desktop application for managing employee data, built with Python and Tkinter.

## Features

- **Employee Data Management**: Add, update, delete, and view employee records
- **Search Functionality**: Search employees by ID, name, or department
- **Data Persistence**: SQLite database for storing employee information
- **User-Friendly Interface**: Clean and intuitive GUI built with Tkinter

## Requirements

- Python 3.6 or higher
- Tkinter (usually comes with Python installation)
- SQLite3 (included in Python standard library)

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Run the application:

```bash
python main.py
```

## Usage

### Adding an Employee
1. Fill in the employee details in the form on the left side
2. Click the "Add" button

### Updating an Employee
1. Select an employee from the table on the right side
2. Modify the details in the form
3. Click the "Update" button

### Deleting an Employee
1. Select an employee from the table
2. Click the "Delete" button

### Searching for Employees
1. Select a search criterion (ID, Name, or Department)
2. Enter the search text
3. Click the "Search" button

## Database Structure

The application uses a SQLite database with a single table:

### Employees Table
- `id`: INTEGER PRIMARY KEY
- `name`: TEXT NOT NULL
- `email`: TEXT
- `phone`: TEXT
- `department`: TEXT
- `designation`: TEXT
- `salary`: REAL

## GitHub Deployment

For detailed instructions on how to deploy this project to GitHub, please refer to the [GitHub Deployment Guide](GITHUB_DEPLOYMENT.md) included in this repository.

## License

This project is licensed under the MIT License - see the LICENSE file for details.