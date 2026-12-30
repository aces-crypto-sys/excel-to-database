# Like a Dream — Excel to PostgreSQL

Python application for migrating and managing sales data from Excel into a PostgreSQL relational database.

## Technologies

- Python
- PostgreSQL
- SQLAlchemy
- Pandas
- OpenPyXL
- Psycopg2
- Flet

## Project Structure

- `src/`: Python application source code.
- `sql/`: SQL scripts for database creation, data manipulation and validation.
- `docs/`: Project documentation.
- `diagrams/`: Database diagrams.
- `requirements.txt`: Python dependencies.

## Configuration

Create a `.env` file with your local database credentials before running the application.

Excel files, environment variables and virtual environments are excluded from version control.

## Installation

Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
```

Activate it and run:

```bash
pip install -r requirements.txt
```

Database configuration and execution instructions will be documented as the project evolves.