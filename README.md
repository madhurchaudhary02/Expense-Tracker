# Expense Tracker

A command-line based Expense Tracker built using Python, SQLite and Matplotlib. This application helps users manage daily expenses, monitor monthly budgets and visualize spending patterns.

## Features

- **Add Expenses:** Record expenses with amount, category, date and notes.
- **Edit Expenses:** Update existing expense records.
- **Delete Expenses:** Remove unwanted expense records.
- **Search Expenses:** Search expenses by category and date.
- **Monthly Summary:** View monthly spending information.
- **Expense Visualization:** Generate charts using Matplotlib.
- **Budget Management:** Set monthly budgets for different categories.
- **Budget Alerts:** Receive warnings when spending reaches 80% of the budget or exceeds it.
- **CSV Export:** Export expense records into a CSV file.
- **Input Validation:** Prevent invalid amounts and empty categories.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| Matplotlib | Data visualization |
| CSV | Exporting expense records |
| VS Code | Code editor |

## Project Structure

```text
expense-tracker/
│
├── main.py
├── db.py
├── budget.py
├── reports.py
├── export.py
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Install Python

Download Python from https://www.python.org/downloads/

### 2. Install Matplotlib

Open the terminal and run:

```bash
py -m pip install matplotlib
```

### 3. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 4. Open the project folder

```bash
cd expense-tracker
```

### 5. Run the application

```bash
py main.py --help
```

Use the displayed help information to see the available commands and their arguments.

## Database

The application uses SQLite to store expense records and monthly budgets. The database is created and managed by the Python application.

## Future Improvements

- Add a graphical user interface (GUI).
- Add monthly and yearly analytics.
- Add expense filtering and sorting.
- Generate downloadable PDF reports.
- Add user authentication.

## Author

Developed as a Python learning and portfolio project.