class field:
    
    data: object

    def __init__(self):
        self.id = 0
        self.name = "no_name"

    def add_data(self, attr):
        self.data = attr

    def get_data(self):
        return self.data