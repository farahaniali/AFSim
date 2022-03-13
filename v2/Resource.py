from MyUtil import *

class ResourceType:
    name = ''

    def __init__(self, name):
        self.name = name


class ResourceGroup:
    members = []

    def __init__(self):
        pass

    def register(self, new_member):
        # need to check if it is there ?
        self.members.append(new_member)

    def unregister(self, old_member):
        self.members.remove(old_member)


class Resource:
    type: ResourceType
    groups = []

    def add_group(self, group: ResourceGroup):
        self.groups.append(group)
        group.register(self)

    def remove_group(self, old_group: ResourceGroup):
        self.groups.remove(old_group)
        old_group.unregister(self)

    def __init__(self, resource_type: ResourceType):
        self.type = resource_type


class ResourceGenerator:
    available_resource_types = []

    def create_resource_type(self, number):
        for i in range(number):
            rt = "resource_" + str(i)
            self.available_resource_types.append(rt)

    def __init__(self, resource_type_number):
        self.create_resource_type(resource_type_number)

    def create_normal_random_resources(self, num_res):
        result = []
        num_types = len(self.available_resource_types)
        rnd = Util.create_norm_dist(num_res, 0, num_types-1, 3.5)
        for i in range(num_res):

            res = Resource(self.available_resource_types[rnd[i]])
            result.append(res)
        return result

    def create_normal_random_resources_from_types(self, num_res, types):
        result = []
        num_types = len(types)
        for i in range(num_res):
            rnd = Util.pure_normal_dist(1,0,num_types-1,5.5)[0]
            res = Resource(types[rnd])
            result.append(res)
        return result


    def create_random_resources(self, num_res):
        result = []
        num_types = len(self.available_resource_types)
        for i in range(num_res):
            rnd = random.Random().randint(0, num_types - 1)
            res = Resource(self.available_resource_types[rnd])
            result.append(res)
        return result


    def create_random_restricted_band_resource(self, num_res, resource_type):
        result = []
        num_types = len(resource_type)
        for i in range(num_res):
            rnd = random.Random().randint(0, num_types - 1)
            res = Resource(resource_type[rnd])
            result.append(res)


# rg = ResourceGenerator(10)
#
# res = rg.create_normal_random_resources(2000)
# import matplotlib.pyplot as plt
# l = []
# for r in res:
#     l.append(r.type.name)
#
# plt.hist(l)
# plt.show()