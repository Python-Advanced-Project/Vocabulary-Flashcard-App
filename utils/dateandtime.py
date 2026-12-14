from datetime import datetime

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class DateAndTime         -> Returns a dictionary the current day, date and time.
"""


class DateAndTime:
    def __init__(self) -> None:
        pass

    """TODO: Use the datetime module to find the current,
        day, date and time (12 hour format, no seconds) and
        return a dictionary containing these values in the
        specified format.
    """

    def get_datetime(self):
        now = datetime.now()
        day = now.strftime("%A")
        date = [now.day, now.month, now.year]
        time = [int(now.strftime("%I")), now.minute]
        return {
            "day": day,
            "date": date,
            "time": time,
        }


"""
    DATETIME EXAMPLE FORMAT 

    dictionary = {
        "day": "Monday",
        "date": [dd, mm, yyyy],
        "time": [hh, mm]
    }
"""
