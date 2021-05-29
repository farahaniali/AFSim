from Models.Time import Time


class TimeDimension:
    times: list

    def __init__(self):
        self.times = []

    def add_time(self, new_time):
        new = Time(new_time)
        for t in self.times:
            if t.time > new_time:
                return self.times.insert(self.times.index(t), new)

        return self.times.append(new)

    def get_time(self, time):
        for t in self.times:
            if t.time == time:
                return t
        return self.add_time(time)
