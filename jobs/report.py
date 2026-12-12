"""The nightly report. It divides by the number of rows, which can be zero."""
rows = []
print("building the report")
average = sum(rows) / len(rows)  # ZeroDivisionError: the bug to fix
print(f"average: {average}")
