# Job Tracker (CLI + SQLite)

A Python command-line application for tracking job applications, statuses, follow-ups, and notes using a local SQLite database.

## Motivation

During my job search, I wanted a intuitive, new way to track my applications besides using my phone. I decided to make this project to practice real-world software engineering patterns. This displays a clean architecture, database features, and a robust CLI design. 

## Features

- Add job applications with company, role, location, and application date
- Update application status (applied, interview, offer, rejected, archived)
- Update location and notes for existing applications
- Filter applications by status
- Track follow-up dates
- Export all applications to CSV 
- Persistent local storage using SQLite
- Clean, readable terminal output using Rich

## Tech Stack
- **Language:** Python 3
- **CLI Framework:** Typer
- **Database:** SQLite
- **Terminal UI:** Rich
- **Architecture:** Repository pattern

## Project Structure

job_tracker/
    app/
        cli.py # CLI commands and user interaction
        repo.py # Database access layer (repository)
        models.py # Application data models
        db.py # Database connection and schema
        init.py
    data/
        jobs.db # SQLite database (generated at runtime)
    test/
    README.md


## Installation & Setup

- Requirements
    - Python 3.10+

Make sure you install:
pip install typer rich


## How to Use

Use python -m app.cli --help to get 
- Usage
    Add a new application
    python -m app.cli add \
        -c "TestCo" \
        -r "IT Support" \
        -l "Baltimore, MD" \
        --date YYYY-MM-DD 
    
    List applications
    python -m app.cli list --limit 10

    Update application status
    python -m app.cli set-status {app_id} interview

    Update location 
    python -m app.cli set-location 1 "Remote" 

    Add notes
    python -m app.cli note 1 "Passed phone screen, onsite pending"

    Export to CSV
    python -m app.cli export-csv



## Design Decision
* A CLI-first approach was chosen for speed, simplicity, and portability.
* SQLite provides reliable local persistence without external dependecies.
* The repository pattern separates databased logic from CLI logic, improving maintainability    and extensibility.
* Parameterized SQL queries ae used to ensure safe and robust database operations. 




## References 
- Python Standard Library Documentation
https://docs.python.org/3/library/


-SQLite Documentation
https://www.sqlite.org/.html



- Typer Documentation 
https://typer.tiangolo.com/


- Rich Documentation
https://rich.readthedocs.io/


- Command Line Interface Guidelines
https://clig.dev/

- Fowler, M. *Repository Pattern*
https://martinfowler.com/eaaCatalog/repository.html


## Future Improvements

- Increase functionality and Quality of Life while using 
- FastAPI backend with REST endpoints
- Authentication and multi-user support
- Automated testing using pytest
