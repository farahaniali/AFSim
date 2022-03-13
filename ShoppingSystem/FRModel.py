from ShoppingSystem.Configs import FRBuildConfig
# from ShoppingSystem.EnvironmentModel import draw_graphs
from ShoppingSystem.MyUtil import Util as util


class Preference:
    def __init__(self):
        self.l1 = []
        self.l2 = []


class Weight:
    def __init__(self):
        self.fr_list = []
        self.weight = 0.0


class FRNode:

    def __init__(self, parent, config: FRBuildConfig, left: list):
        if parent is None:
            self.level = 1
        else:
            self.level = parent.level + 1
        self.config = config
        self.parent = parent
        self.or_child = []
        self.and_child = []
        self.resources = []
        self.affected = []
        self.resource_titles = []
        self.output_resource = []
        self.output_resource_titles = []
        self.left = left
        self.time = config.time

    def build(self):

        if self.left[0] == 1:
            return
        if self.config.num_layers <= self.level:
            return
        number_of_child = util.create_norm_dist(1, 0, (self.config.fr_per_fr * 2) - 1, self.config.normal_dist_intensity)[0]
        if ((self.config.fr_amount - self.left[0]) < ((self.config.fr_amount * 10) / 100)) \
                and number_of_child == 0:
            number_of_child = self.config.fr_per_fr
        or_to_and = util.create_random(1, 0, 1)[0]
        or_to_and_flag = True
        if or_to_and < self.config.or_to_and_ratio:
            or_to_and_flag = False
        else:
            or_to_and_flag = True
        left = self.left[0]
        for ch in range(number_of_child):
            if left - ch == 1:
                return
            self.left[0] = (left - ch) - 1
            frnode = FRNode(self, self.config, self.left)
            if or_to_and_flag:
                self.or_child.append(frnode)
            else:
                self.and_child.append(frnode)

        for node in self.or_child:
            node.build()

        for node in self.and_child:
            node.build()


class FRBuilder:
    def __init__(self, config: FRBuildConfig):
        self.config = config
        self.nodes = []
        self.resources = config.resources
        self.edges = []

    def remove_from_parent(self, node: FRNode):
        parent = node.parent
        if parent == None:
            print(node.and_child)
            print(node.or_child)
            exit(-2)
        for n in parent.or_child:
            if n == node:
                parent.or_child.remove(n)
        for n in parent.and_child:
            if n == node:
                parent.and_child.remove(n)

    def delete_fr_from_tree(self, node_to_delete: FRNode):
        self.nodes.remove(node_to_delete)
        try:
            self.edges.remove(node_to_delete)
        except ValueError:
            pass
        for n in node_to_delete.and_child:
            self.delete_fr_from_tree(n)
        for n in node_to_delete.or_child:
            self.delete_fr_from_tree(n)
        return

    def attach_child_tree(self, new_nodes, level):
        if len(new_nodes) == 0:
            print("error: number of adding nodes is zerO!")
        specific_level_nodes = []
        for n in self.nodes:
            if n.level == level:
                if len(n.and_child) != 0 or len(n.or_child) != 0:
                    specific_level_nodes.append(n)

        if len(specific_level_nodes) == 0:
            level = 1
            node = self.nodes[0]
        else:
            rand = util.create_random(1, 0, len(specific_level_nodes) - 1)
            node = specific_level_nodes[int(rand[0])]

        # update new nodes level.
        for n in new_nodes:
            n.level += level
        #
        if len(node.and_child) > 0:
            node.and_child.append(new_nodes[0])
        else:
            node.or_child.append(new_nodes[0])
        new_nodes[0].parent = node
        self.nodes += new_nodes

        self.fill_edges_nodes()

    def build(self):

        conf = self.config

        left = [self.config.fr_amount]
        self.firstnode = FRNode(None, conf, left)
        self.firstnode.build()
        self.travers_nodes(self.firstnode)
        self.connect_FRs_resources()
        self.connect_FRs_stakeholders()

    def fill_edges_nodes(self):
        edge_nodes = []
        for n in self.nodes:
            if len(n.or_child) == 0 and len(n.and_child) == 0:
                edge_nodes.append(n)
        self.edges = edge_nodes

    def connect_FRs_stakeholders(self):
        st_pr_fr = self.config.avg_st_per_fr
        for n in self.nodes:
            number_of_st = util.create_random(2, 1, st_pr_fr * 2)[0]
            st_ids = util.pure_normal_dist(number_of_st, 0, len(self.config.stakeholders) - 1, self.config.normal_dist_intensity)
            for id in st_ids:
                n.affected.append(self.config.stakeholders[id])

    def connect_FRs_resources(self):
        res_fr_con_style = self.config.resource_fr_connection_style
        intensity = self.config.normal_dist_intensity
        self.fill_edges_nodes()
        avg_num_res_per_fr = self.config.avg_num_of_res
        avg_num_res_title_per_fr = self.config.avg_num_of_restitle
        num_of_all_res_title = len(self.resources)
        edges = self.edges

        for n in edges:
            t = util.pure_normal_dist(2, 0, avg_num_res_per_fr * 2, intensity / 2)
            num_of_res = t[0]
            num_of_out_res = t[1]
            if res_fr_con_style == "normal":
                resources_ids = util.pure_normal_dist(num_of_res, 0, num_of_all_res_title - 1, intensity)
                out_resources_ids = util.pure_normal_dist(num_of_out_res, 0, num_of_all_res_title - 1, intensity)
            elif res_fr_con_style == "uniform":
                resources_ids = util.create_random(num_of_res, 0, num_of_all_res_title - 1)
                out_resources_ids = util.create_random(num_of_out_res, 0, num_of_all_res_title - 1)

            else:
                exit(-300)
            for i in resources_ids:
                n.resources.append(self.resources[i])
            for j in out_resources_ids:
                n.output_resource.append(self.resources[j])

            titles = {}
            for r in n.resources:
                titles.update({r: "1"})

            titles_list = [key for key in titles]
            n.resource_titles = titles_list

    def connect_FRs_resources2(self):
        intensity = self.config.normal_dist_intensity
        self.fill_edges_nodes()
        avg_num_res_per_fr = self.config.avg_num_of_res
        avg_num_res_title_per_fr = self.config.avg_num_of_restitle
        num_of_all_res_title = len(self.resources)

        list_num_of_res_title_for_each_fr = util.pure_normal_dist(len(self.edges), 1, avg_num_res_title_per_fr * 2,
                                                                  intensity)
        list_num_of_res_for_each_fr = util.pure_normal_dist(len(self.edges), 0, (avg_num_res_per_fr * 2) - 1, intensity)
        list_num_of_out_res_for_each_fr = util.pure_normal_dist(len(self.edges), 0, (avg_num_res_per_fr * 2) - 1,
                                                                intensity)

        for n in range(len(self.edges)):
            node = self.edges[n]
            resources_titles = []
            resources = []
            output_resources = []
            num_of_title = list_num_of_res_title_for_each_fr[n]
            num_of_res = list_num_of_res_for_each_fr[n]
            num_of_out_res = list_num_of_out_res_for_each_fr[n]
            titles_ids = util.pure_normal_dist(num_of_title, 0, num_of_all_res_title - 1, intensity)

            for i in titles_ids:
                resources_titles.append(self.resources[i])

            if num_of_res == 0:
                pass
            else:
                resources_ids = util.pure_normal_dist(num_of_res, 0, num_of_title - 1, intensity)
                for i in resources_ids:
                    resources.append(resources_titles[i])

            if num_of_out_res == 0:
                pass
            else:
                out_resources_ids = util.pure_normal_dist(num_of_out_res, 0, num_of_title - 1, intensity)
                for i in out_resources_ids:
                    output_resources.append(resources_titles[int(i * self.config.resource_output_offset)])

            node.resource_titles = resources_titles
            node.output_resource = output_resources
            node.resources = resources
            if self.config.identical_in_out:
                node.output_resource = resources_titles

    def travers_nodes(self, firstnode):

        self.nodes.append(firstnode)
        for n in firstnode.or_child:
            self.travers_nodes(n)
        for n in firstnode.and_child:
            self.travers_nodes(n)
        return

    def remove_by_percent(self, perc):
        edges = self.edges

        number_to_del = int(util.percentify(len(edges), perc))
        number_to_del = util.create_random(1, 0, number_to_del)[0]
        if number_to_del == 0 or len(edges) == 0:
            return
        ids = util.create_random(number_to_del, 0, len(edges) - 1)

        for i in ids:
            self.remove_from_parent(edges[i])
        ids.sort(reverse=True)

        temp_ids = ids.copy()
        for i in range(len(ids)):
            if i > 0:
                if ids[i] == ids[i - 1]:
                    temp_ids.remove(ids[i])
        for i in temp_ids:
            self.delete_fr_from_tree(edges[i])

    def remove_by_level(self, level):
        nodes_in_level = []
        for n in self.nodes:
            if n.level == level:
                nodes_in_level.append(n)
        if len(nodes_in_level) == 0:
            return
        if len(nodes_in_level) == 1:
            id = 0
        else:
            id = util.create_random(1, 0, len(nodes_in_level) - 1)[0]

        node_to_delete = nodes_in_level[id]
        self.delete_fr_from_tree(node_to_delete)
