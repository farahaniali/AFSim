
from Models.Time.TimeDimension import TimeDimension


class Resource:
    # ids: set
    # time_dimension: TimeDimension
    # _tuples: list
    # _changes: list

    def set_name(self,name):
        self.name = name

    def __init__(self):
        self.name = ""
    # @classmethod
    # def _getid_(cls):
    #     return cls.ids
    #
    # def __init__(self):
    #     self.id = 0
    #     self.name = "no_name"
    #
    # def add_tuple(self, attr, val):
    #     self._tuples.update({attr: val})
    #
    # def add_tuple_bytime(self, attr, val, time):
    #     self._tuples.update({attr: val})
    #     self._changes.insert({time, "add"}, {attr, val})
    #
    # def get_tuple_by_attr(self, attr):
    #     return self._tuples.get(attr)
    #
    # # def get_tuple_by_attrdata(self, i):
    # #     for row in self._tuples:
    # #         id = row.get_data()
    # #         if id == i:
    # #             return self._tuples.get(row)
    # #     return
    #
    # def remove_tuple_by_attr(self, attr):
    #     self._tuples.pop(attr)
    #     return
    #
    # def remove_tuple_by_attr_bytime(self, attr, time):
    #     val = self._tuples.pop(attr)
    #     self._changes.insert({time, "del"}, {attr, val})
    #     return
    # # def remove_tuple_by_attrdata(self, attrdata):
    # #     for row in self._tuples:
    # #         if row.get_data == attrdata:
    # #             self._tuples.pop(row)
    # #     return

