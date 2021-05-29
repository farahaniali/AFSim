import AttributeValueTuple


class Resource:
    ids: set

    _tuples = {}


    @classmethod
    def _getid_(cls):
        return cls.ids

    def __init__(self):
        self.id = 0
        self.name = "no_name"

    def add_tuple(self, attr, val):
        self._tuples.update({attr: val})

    def get_tuple_by_attr(self, attr):
        return self._tuples.get(attr)

    def get_tuple_by_attrdata(self, i):
        for row in self._tuples:
            id = row.get_data()
            if id == i:
                return self._tuples.get(row)
        return

    def remove_tuple_by_attr(self, attr):
        for row in self._tuples:
            if row == attr:
                self._tuples.pop(attr)
        return

    def remove_tuple_by_attrdata(self, attrdata):
        for row in self._tuples:
            if row.get_data == attrdata:
                self._tuples.pop(row)
        return

