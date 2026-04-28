# Project Employee Management System (Tkinter + Python)

A desktop **Employee Management System** built with **Python** and **Tkinter**.  
It follows a simple layered structure (**views → services → models → database**) and includes an SQL schema plus tests.

## Tech Stack
- **Language:** Python (100%)
- **GUI:** Tkinter
- **Database:** SQL (see `tkinter_app/schema.sql`)
- **License:** MIT

## Project Structure
```text
.
├── tkinter_app/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   │   ├── department.py
│   │   │   ├── employee.py
│   │   │   └─��� user.py
│   │   ├── services/
│   │   │   ├── auth.py
│   │   │   ├── employee_service.py
│   │   │   └── payroll_service.py
│   │   ├── utils/
│   │   │   ├── db.py
│   │   │   └── style.py
│   │   └── views/
│   │       ├── login.py
│   │       ├── dashboard.py
│   │       ├── employee.py
│   │       ├── department.py
│   │       ├── attendance.py
│   │       ├── leave.py
│   │       ├── payroll.py
│   │       └── performance.py
│   ├── requirements.txt
│   ├── schema.sql
│   └── tests/
│       ├── test_services/
│       └── test_views/
├── LICENSE
└── README.md
```

## Features (Modules)
This app contains UI screens/modules for:
- **Authentication/Login**
- **Dashboard**
- **Employee management**
- **Department management**
- **Attendance**
- **Leave management**
- **Payroll**
- **Performance**

## Setup & Installation

### 1) Clone the repository
```bash
git clone https://github.com/talhaahmad05/Project-Employee-Managment-System.git
cd Project-Employee-Managment-System
```

### 2) Create and activate a virtual environment (recommended)
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 3) Install dependencies
```bash
pip install -r tkinter_app/requirements.txt
```

## Database Setup
1. Create a database using the SQL in:
   - `tkinter_app/schema.sql`
2. Configure database connection settings (typically found/handled in):
   - `tkinter_app/app/utils/db.py`

> If you tell me which database you’re using (SQLite/MySQL/PostgreSQL) and how `db.py` is configured, I can tailor these steps exactly.

## Run the Application
From the project root:
```bash
python tkinter_app/app/main.py
```

## Tests
Tests are located in:
- `tkinter_app/tests/test_services`
- `tkinter_app/tests/test_views`

Run them with:
```bash
pytest
```

## License
This project is licensed under the **MIT License**. See the `LICENSE` file for details.
