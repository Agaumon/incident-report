# Incident Report Management System

A command-line application built with Python to create, organize, search, and manage incident reports. The project explores how structured data and menu-driven workflows can support basic incident recordkeeping.

## Features

- **Create incident reports:** Record incident type, location, severity, and description.
- **View reports:** Display recorded incidents in a readable format.
- **Search records:** Filter incidents by type, location, or severity.
- **Add incidents:** Append new reports during a session.
- **Delete records:** Remove selected incident reports.
- **Interactive menu:** Navigate the application's available functions through a command-line interface.

## Technologies

- Python 3
- Lists and dictionaries
- Functions and loops
- Conditional logic
- Command-line input and output

## Getting Started

### Prerequisites

- Python 3 installed on your system.

### Installation

Clone the repository:

```bash
git clone https://github.com/Agaumon/incident-report.git
cd incident-report
```

### Run the application

```bash
python index.py
```

Depending on your system, you may need to use `python3 index.py` instead.

## How It Works

The application collects incident information through user prompts and organizes each report as a Python dictionary. Reports are stored in a list and can be viewed, searched, added, or deleted through the interactive menu.

## Current Limitations

- Incident records are held in memory and are not saved between application runs.
- The application is a learning project, not a production incident-management system.
- Input validation and error handling can be expanded.

## Future Improvements

- Add persistent storage using JSON or SQLite.
- Improve input validation and error handling.
- Add timestamps and unique incident identifiers.
- Expand search functionality and reporting options.

## Learning Objectives

This project provided hands-on practice with Python functions, data structures, user input, control flow, and building an interactive command-line application.

## Author

[Agaumon](https://github.com/Agaumon)
