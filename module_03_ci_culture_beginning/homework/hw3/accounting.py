from flask import Flask



app = Flask(__name__)

storage = {}


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int):
    """
    Adds an expense amount for a specific date (format YYYYMMDD).
    Updates the monthly and yearly totals accordingly.
    """
    year = int(date[:4])
    month = int(date[4:6])

    year_data = storage.setdefault(year, {})
    # Update total expenses for the year
    year_data['total'] = year_data.get('total', 0) + number
    # Update expenses for the specific month
    year_data[month] = year_data.get(month, 0) + number

    return f"Added {number} rubles for {date}"

@app.route("/calculate/<int:year>")
def calculate_year(year: int):
    """
    Returns the total expenses for the specified year.
    Returns '0' if no record exists for the year.
    """
    if year not in storage:
        return "0"
    return str(storage[year].get('total', 0))

@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int):
    """
    Returns the total expenses for the specified year and month.
    Returns '0' if no record exists for the given year/month.
    """
    if year not in storage:
        return "0"
    return str(storage[year].get(month, 0))


if __name__ == "__main__":
    app.run(debug=True)
