import matplotlib.pyplot as plt
from db import connect

def monthly_summary(month):          # month = "2026-12"
    with connect() as conn:
        return conn.execute(
            """SELECT category, SUM(amount) FROM expenses
               WHERE strftime('%Y-%m', date) = ?
               GROUP BY category""", (month,)
        ).fetchall()

def plot_by_category(month):
    data = monthly_summary(month)
    if not data:
        print("No data for that month."); return
    cats, totals = zip(*data)
    plt.bar(cats, totals)
    plt.title(f"Spending by Category - {month}")
    plt.xlabel("Category"); plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()