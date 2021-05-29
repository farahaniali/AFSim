import Field


class AttributeValueTuple:
    attribute: Field
    value: Field

    def __init__(self):
        self.list = []
        self.id = 0
        self.name = "no_name"
        self.attribute = Field()
        self.value = Field()

    def add_tuple(self, attr, val):
        self.attribute.add_attribute(attr)
        self.value.add_value(val)

    def add_attribute(self, attr):
        self.attribute.add_attribute(attr)

    def add_value(self, val):
        self.value.add_value(val)

    def get_tuple(self):
        return self

    def get_attribute(self):
        self.attribute.get_attribute()

    def get_value(self):
        return self.value.get_value()



