from datetime import datetime


class DateAndTime:
    """Provide the current day, date, and 12-hour time as one dictionary."""

    def __init__(self) -> None:
        pass

    def get_datetime(self):
        # Read the clock once so all three values come from the same moment.
        now = datetime.now()
        # "%A" gives the full weekday name, such as "Monday".
        day = now.strftime("%A")
        # Store the date as a list because JSON has no tuple type and the GUI
        # expects [day, month, year] in that order.
        date = [now.day, now.month, now.year]
        # "%I" gives a zero-padded 12-hour clock; int() removes the leading
        # zero so the saved list holds plain numbers like [4, 5].
        time = [int(now.strftime("%I")), now.minute]
        return {
            "day": day,
            "date": date,
            "time": time,
        }
