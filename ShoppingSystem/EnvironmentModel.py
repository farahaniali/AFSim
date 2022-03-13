from ShoppingSystem.FRModel import FRNode, FRBuilder
from ShoppingSystem.ResourceActions import ResourceGenerator
from ShoppingSystem.MyUtil import Util as util
from Models.FairnessRequirements import FairnessRequirement
from ShoppingSystem.Configs import FRBuildConfig


# @dataclass()


class EnvironmentModel:

    def __init__(self):
        self.intensity = 3.4
        self.res_gen = ResourceGenerator(self.intensity)
        self.name = None
        self.fr_builder: FRBuilder
        self.resource_titles = []
        self.stakeholder_pool = []
        self.resource_pool = []
        self.fr_pool = []
        res_gen: ResourceGenerator
        self.weights_pool = []
        self.preferences_pool = []
        return

    def prepare_resource_generator(self, intensity):
        self.res_gen = ResourceGenerator(intensity)
        return

    def prepare_resource_title(self, label_count):
        labels = self.res_gen.generate_labels(label_count)
        self.resource_titles = labels
        return labels

    def prepare_stakeholder_title(self, label_count):
        labels = self.res_gen.generate_labels(label_count)
        self.stakeholder_pool = labels
        return labels

    def fill_stakeholder_pool(self, list):
        self.stakeholder_pool = list

    def create_resource(self, amount, labels, start, end, intensity):
        number_of_resource = len(labels)
        start = util.percentify(start, number_of_resource)
        end = util.percentify(end, number_of_resource)
        result = []
        li =[]
        li = util.pure_normal_dist(amount, start, end-1, intensity)
        # for i in range(amount):
        #     rand = util.pure_normal_dist(1,start, end-1, intensity)[0]
        #     if rand - int(rand) >0.5:
        #         num = int(rand)+1
        #     else:
        #         num = int(rand)
        #
        #     if num < start or num > end-1:
        #         i -=1
        #     else:
        #         li.append(num)

        for i in li:
            result.append(labels[i])
        return result

    def add_resource(self, res):
        self.resource_pool.append(res)
        return

    def remove_resources_by_list(self, res):
        for r in res:
            try:
                self.resource_pool.remove(r)
            except ValueError:
                print("error in deleting resource ", r)

        return

    def prepare_fr_pool(self, amount, config: FRBuildConfig):
        fr_list = []
        res_amount = config.avg_num_of_res
        resources = config.resources
        intensity = config.normal_dist_intensity
        res_length = len(resources)
        res_in_group = config.res_in_group
        normal_dist_length = int(res_length / res_in_group)

        for i in range(amount):
            fr = FairnessRequirement(None)
            normal_res = util.pure_normal_dist(res_amount, 0, res_length, intensity)
            temp = []

            for res in normal_res:
                for group in res_in_group:
                    tmp_idx_base = int((res * res_in_group) + group)
                    temp.append(resources[tmp_idx_base])

            fr.resources = temp
            fr_list.append(fr)

        fr_per_fr = config.fr_per_fr
        or_to_and_ratio = config.or_to_and_ratio
        num_layers = config.num_layers

    def add_resource(self, res):
        self._pool.append(res)

    def remove_resource(self, name):
        for r in self._pool:
            if r.get_name() == name:
                self._pool.remove(r)

    def assign_stakeholders_to_fr_pool(self):
        nodes = self.fr_pool
        stakeholders = self.stakeholder_pool


def draw_graphs(firstnode: FRNode, space):
    print(space, "L", firstnode.level, end=' ')
    if len(firstnode.or_child) == 0 and len(firstnode.and_child) == 0:
        print("0", end='')
    else:
        print(len(firstnode.or_child) + len(firstnode.and_child), end='')
    space = space + "  "
    for n in firstnode.or_child:
        print()
        draw_graphs(n, space)
    for n in firstnode.and_child:
        print()
        draw_graphs(n, space)
    return


class FRMaintainer(FRBuilder):
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

    def find_possible_inconflict_frs(self):
        pass

    def find_inconflict_frs(self):
        pass


"""
import random

class Node:
    parent   = None
    level    = 0
    children = []

    def __init__(self, parent = None, level = 0):
        self.parent = parent
        self.level  = level

    def build(self, max_levels):
        if self.level >= max_levels:
            return

        for i in range(random.randint(0, 4)):
            child = Tree(self, self.level + 1)
            child.build(max_levels)
            self.children.append(child)

    def is_leaf(self):
        return len(self.children)

class AndOp(Node):
    def iterator(self):
        yield x



class OrOp(Node):
    pass

class ReqNode(Node):
    data1
    data2




Node [
    ReqNode0 [

    ]
    AndOp [
        ReqNode1
        ReqNode2 [
            AndOp [
                ReqNode7
            ]
        ]
        ReqNode3
        ReqNode4
    ]
    OrOp [
        ReqNode5
        ReqNode6
    ]
]





"""
