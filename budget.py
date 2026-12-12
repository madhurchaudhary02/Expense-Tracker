from db import connect


def set_budget(category, limit):
    if not category.strip():
        print("Error: Category cannot be empty.")
        return

    if limit <= 0:
        print("Error: Budget must be greater than zero.")
        return

    with connect() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO budgets VALUES (?, ?)",
            (category.strip(), limit)
        )

    print(f"Budget set successfully for {category}: ₹{limit:.2f}")



def check_budget(category, month):
    with connect() as conn:
        spent = conn.execute(
            """
            SELECT COALESCE(SUM(amount), 0)
            FROM expenses
            WHERE category = ?
            AND strftime('%Y-%m', date) = ?
            """,
            (category, month)
        ).fetchone()[0]

        row = conn.execute(
            "SELECT monthly_limit FROM budgets WHERE category = ?",
            (category,)
        ).fetchone()

    if row:
        limit = row[0]
        percentage = (spent / limit) * 100

        if spent > limit:
            print(f"⚠ Budget exceeded for {category}!")
            print(f"Spent: ₹{spent:.2f} / Budget: ₹{limit:.2f}")

        elif percentage >= 80:
            print(f"⚠ Warning! You have used {percentage:.1f}% of your {category} budget.")
            print(f"Spent: ₹{spent:.2f} / Budget: ₹{limit:.2f}")