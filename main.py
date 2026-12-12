import argparse
from datetime import date
import db, reports, budget

def main():
    db.init_db()
    p = argparse.ArgumentParser(description="Expense Tracker")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add")
    a.add_argument("amount", type=float)
    a.add_argument("category")
    a.add_argument("--date", default=str(date.today()))
    a.add_argument("--note", default="")

    d = sub.add_parser("delete"); d.add_argument("id", type=int)

    s = sub.add_parser("search")
    s.add_argument("--category"); s.add_argument("--start"); s.add_argument("--end")

    m = sub.add_parser("summary"); m.add_argument("month")
    c = sub.add_parser("chart");   c.add_argument("month")
    b = sub.add_parser("budget")
    b.add_argument("category");
    b.add_argument("limit", type=float)
    e = sub.add_parser("export")
    args = p.parse_args()

    
    if args.cmd == "add":
        if args.amount <= 0:
            print("Error: Expense amount must be greater than zero.")

        elif not args.category.strip():
            print("Error: Category cannot be empty.")

        else:
            db.add_expense(args.amount, args.category.strip(), args.date, args.note)
            budget.check_budget(args.category.strip(), args.date[:7])
            print("Expense added successfully!")

    elif args.cmd == "delete":
        db.delete_expense(args.id)
        print("Expense deleted successfully!")
    elif args.cmd == "search":
        for row in db.search(args.category, args.start, args.end):
            print(row)
                  
    elif args.cmd == "summary":
        for cat, total in reports.monthly_summary(args.month):
            print(f"{cat:15} {total:10.2f}")
    elif args.cmd == "chart":
        reports.plot_by_category(args.month)
    elif args.cmd == "budget":
        budget.set_budget(args.category, args.limit)
        print(f"Budget set for {args.category}: {args.limit:.2f}")

    elif args.cmd == "export":
        import export
        export.export_expenses()
if __name__ == "__main__":
    main()