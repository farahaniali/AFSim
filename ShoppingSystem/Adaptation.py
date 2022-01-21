from ShoppingSystem.EnvironmentModel import EnvironmentModel
from ShoppingSystem.FRModel import FRBuilder, FRNode, FRBuildConfig


def find_shared_labels(titles):
    conflicts_text = []
    conflicts = 0
    for i in range(len(titles)):
        l1 = titles[i]
        for j in range(len(titles)):
            if j <= i:
                continue
            l2 = titles[j]
            count = 0

            for ti in l2:
                if (l1.count(ti)):
                    count += 1
                    conflicts_text.append(ti)
            if count > 0:
                conflicts += 1

    return conflicts, conflicts_text


def accumulate_frs_resources(frs: list):
    result = []
    for fr in frs:
        result += fr.resources


def max_number_possible_fr_combinations(possibles: list) -> list:

    best_num = 0
    best = []
    for p in possibles:
        if len(p) > best_num:
            best = p
            best_num = len(p)

    return best

def most_weight_possible(possibilities:list, frs_weight : dict) -> list :
    weight = 0
    result = []
    for p in possibilities:
        temp_weight=0
        for fr in p:
            temp_weight += frs_weight[fr]
        if temp_weight > weight:
            result = p
            weight = temp_weight

    return result

def calculated_weight (fr_list: list, frs_weighted: dict):
    weight = 0.0
    for fr in fr_list:
        weight += frs_weighted[fr]
    return weight


def best_possible_fr_combinations(frs: list, resources: list) -> list:
    pass


def all_possible_fr_comb(frs:list, resources:list):
    for i in range(len(frs)):
        pos = all_possible_fr_combinations(frs[i:], resources)
        if pos != []:
            return pos
    return pos

def all_possible_fr_combinations(frs: list, resources: list) -> list:
    if len(frs) == 0:
        return []
    resources = resources.copy()
    new_frs = frs[1:]
    # id = -1
    # for i in range(len(frs)):
    #
    #     for r in frs[i].resources:
    #         try:
    #             resources.remove(r)
    #         except ValueError:
    #             break
    #     id = i
    # results = []
    # if id == -1:
    #     return []
    # results.append(frs[0])

    for r in frs[0].resources:
        try:
            resources.remove(r)
        except ValueError:
            return []
    results =[]

    temp_frs = new_frs.copy()
    for fr_id in range(len(new_frs)):
        temp_res = resources.copy()
        # temp_frs.remove(new_frs)
        res = all_possible_fr_combinations(temp_frs[fr_id:].copy(), temp_res)
        if res == []:
            continue
        results += res
    if len(results) == 0:
        results.append([frs[0]])
    else:
        for r in results:
            r.append(frs[0])

    return results


def first_greedy_option(frs: list, resources: list) -> list:
    resources = resources.copy()
    result = []
    for fr in frs:
        flag = True
        for r in fr.resources:
            try:
                resources.remove(r)
            except ValueError:
                flag = False
                # break
                return result
        # if flag:
        #     result.append(fr)
        result.append(fr)
    return result


class AdaptationManager:

    def __init__(self, environement: EnvironmentModel):
        self.environment = environement
        self.build_frs_weights()

    def find_conflicts(self) -> dict:
        result = {}
        shared_res_num, shared_res_titles = self.find_frs_shared_res()
        shortage_res_num, shared_res = self.find_fr_res_pool_general_shortage()
        int_shortage_res_num, int_shared_res = self.find_fr_res_pool_inteligent_shortage()
        greedy_satisfied_frs = first_greedy_option(self.environment.fr_builder.edges, self.environment.resource_pool)
        possibilities = all_possible_fr_comb(self.environment.fr_builder.edges, self.environment.resource_pool)
        max_num_frs = max_number_possible_fr_combinations(possibilities)
        weight_numbered = calculated_weight(max_num_frs, self.frs_weights)
        weighted_satisfied_frs = most_weight_possible(possibilities, self.frs_weights)
        weight_weighted = calculated_weight(weighted_satisfied_frs, self.frs_weights)
        result.update({"shared_res_num": shared_res_num})
        result.update({"shared_res_titles": shared_res_titles})
        result.update({"shared_res": shared_res})
        result.update({"int_shared_res": int_shared_res})

        result.update({"greedy_satisfied_frs": greedy_satisfied_frs})
        result.update({"max_num_satisfied_frs": max_num_frs})
        result.update({"num_weighted_satisfied_frs": weighted_satisfied_frs})
        result.update({"weight_weighted": weight_weighted})
        result.update({"weight_numbered": weight_numbered})



        return result

    def find_frs_shared_res(self):
        fr_pools = self.environment.fr_pool
        titles = []
        for fr in fr_pools:
            fr: FRNode
            titles.append(fr.resource_titles)

        shared, instances = find_shared_labels(titles)
        dic = {}
        for s in instances:
            d = {s: "hit"}
            dic.update(d)

        # print("number of shared resources between FRs", shared)
        # print("Number of shared titles", len(dic))
        shared_res_title = [key for key in dic.keys()]
        return shared, shared_res_title

    def find_fr_res_pool_general_shortage(self):
        resource_pool = self.environment.resource_pool.copy()
        resource_titles = self.environment.resource_titles
        fr_pool = self.environment.fr_builder.edges
        requested_res = []
        shortage = []

        for fr in fr_pool:
            requested_res += fr.resources

        for r in requested_res:
            try:
                resource_pool.remove(r)
            except ValueError:
                shortage.append(r)

        # print("shortage: ", len(shortage))
        return len(shortage), shortage

    def find_fr_res_pool_inteligent_shortage(self):
        resource_pool = self.environment.resource_pool.copy()
        fr_pool = self.environment.fr_builder.edges
        shortage = []
        for fr in fr_pool:
            shortage_flag = False
            temp_resource_pool = resource_pool.copy()
            for r in fr.resources:
                if shortage_flag == True:
                    continue
                try:
                    resource_pool.remove(r)
                except ValueError:
                    shortage_flag = True
                    resource_pool = temp_resource_pool
                    shortage.append(fr)

        print("Inteligent_shortage: ", len(shortage))
        return len(shortage), shortage

    def build_frs_weights(self):
        nodes = self.environment.fr_builder.edges
        results = {}
        for n in nodes:
            results.update({n:self.get_weight(n)})
        self.frs_weights = results

    def apply_fr(self, conflicts):
        pass

    def get_weight(self, n):
        titles = self.environment.resource_titles
        weight = 0.0
        for r in n.resources:
            i = titles.index(r, 0, len(titles))
            weight+=float(i)
        weight = weight / len(titles)
        return weight
