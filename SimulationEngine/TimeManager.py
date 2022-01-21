from Models.Time import Time
from Models.Time.TimeDimension import TimeDimension


class TimeManager:
    td: TimeDimension

    def __init__(self):
        self.td = TimeDimension()
        print("Time Manager Engine created a TimeDimension")


