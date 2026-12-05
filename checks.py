from datetime import date


def is_date(value):
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def validate(record):
    problems = []
    for field in ("start_date", "renewal_date"):
        value = record[field]
        if value is not None and not is_date(value):
            problems.append(f"{field} {value} is not a YYYY-MM-DD date. Answer again with ISO dates.")
    if problems:
        return problems
    start, renewal = record["start_date"], record["renewal_date"]
    if start and renewal and renewal <= start:
        problems.append(f"renewal_date {renewal} is before start_date {start}. Check the renewal clause and answer again.")
    monthly, annual = record["monthly_fee"], record["annual_total"]
    if monthly is not None and annual is not None and monthly * 12 != annual:
        problems.append(f"monthly_fee {monthly} × 12 is {monthly * 12}, not annual_total {annual}. Check the fees clause and answer again.")
    return problems
