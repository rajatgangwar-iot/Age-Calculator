import calendar
from datetime import date, datetime


def parse_birth_date(date_str: str) -> date:
    parsed = datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
    today = date.today()
    if parsed > today:
        raise ValueError("Birth date cannot be in the future.")
    return parsed


def calculate_exact_age(birth_date: date, on_date: date | None = None) -> tuple[int, int, int]:
    if on_date is None:
        on_date = date.today()
    if birth_date > on_date:
        raise ValueError("Birth date cannot be after target date.")

    years = on_date.year - birth_date.year
    months = on_date.month - birth_date.month
    days = on_date.day - birth_date.day

    if days < 0:
        prev_month = 12 if on_date.month == 1 else on_date.month - 1
        prev_year = on_date.year - 1 if on_date.month == 1 else on_date.year
        days_in_prev_month = calendar.monthrange(prev_year, prev_month)[1]
        days += days_in_prev_month
        months -= 1

    if months < 0:
        months += 12
        years -= 1

    return years, months, days


def main() -> None:
    print("=== Age Calculator ===")
    while True:
        raw = input("Enter date of birth (YYYY-MM-DD) or 'q' to quit: ").strip()
        if raw.lower() == "q":
            break
        try:
            dob = parse_birth_date(raw)
            years, months, days = calculate_exact_age(dob)
            print(f"Exact Age: {years} years, {months} months, {days} days\n")
        except ValueError as exc:
            print(f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
