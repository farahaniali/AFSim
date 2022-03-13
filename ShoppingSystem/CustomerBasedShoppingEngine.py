from ShoppingSystem.Adaptation import AdaptationManager
from ShoppingSystem.Configs import FRBuildConfig
from ShoppingSystem.EnvironmentModel import EnvironmentModel
from ShoppingSystem.FRModel import FRNode
from ShoppingSystem.FRModel import FRBuilder
from ShoppingSystem.MyUtil import Util as util
from ShoppingSystem.MyUtil import Plotter as plotter
from GUI.Widgets import *
from threading import *
from ShoppingSystem.MyUtil import CSVWriter
from ShoppingSystem.ResourceActions import ResourceConsumer, ResourceGenerator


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


class ShoppingEvent:
    Shopper = ""
    Resource = ""



class CustomerBasedShoppingEngine:

    def get_weight(self, n):
        titles = self.environment.resource_titles
        weight = 0.0
        for r in n.resources:
            i = titles.index(r, 0, len(titles))
            weight+=float(i)
        weight = weight / len(titles)
        return weight

    def build_frs_weights(self):
        nodes = self.environment.fr_builder.edges
        results = {}
        for n in nodes:
            results.update({n: self.get_weight(n)})
        self.frs_weights = results

    def create_random_list_shopper(self, stakeholder_pool, percentage):
        rnd_nums = util.create_random(int(len(stakeholder_pool) * percentage / 100) + 1, 0, len(stakeholder_pool) - 1)
        result = []
        for num in rnd_nums:
            result.append(stakeholder_pool[num])
        return result

    def simulation_tick(self, val):

        self.statistics = {}
        # self.pipeline()
        if val == "1":
            self.active_scenario = "stable"
        if val == "2":
            self.active_scenario = "40-40"
        if val == "3":
            self.active_scenario = "30-30"

        shoppers = self.create_random_list_shopper(self.environment.stakeholder_pool, 10)
        shopping_events = self.creat_normal_flat_shopping_request(40, shoppers, self.environment.resource_titles)

        self.store_data_shopping_events(shopping_events)

        print ( "\n shopping  ---- ", len(shopping_events))
        successful_event = self.perform_shopping(shopping_events)

        self.store_data_successful_shopping_actions(successful_event)

        print ("\n succeful ---", len(successful_event))

        # count number of availble items from others
        high_stock_numbers = 0
        for e in successful_event:
            id = self.environment.resource_titles.index(e.Resource)
            if id < len(self.environment.resource_titles)*60/100:
                high_stock_numbers+=1


        if self.active_scenario == "stable":
            incoming_resource = self.resource_generator.generate_resource(len(successful_event), "normal",
                                                                          self.environment.resource_titles, 0, 100)
        else:
            incoming_resource = self.resource_generator.generate_resource(int(len(successful_event)*8/10), "normal",
                                                                          self.environment.resource_titles, 0, 60)
            # incoming_resource += self.resource_generator.generate_resource(int(len(successful_event) * 2 / 10), "normal",
            #                                                               self.environment.resource_titles, 60, 100)
            incoming_resource = self.resource_generator.generate_resource(high_stock_numbers, "normal",
                                                                          self.environment.resource_titles, 0, 60)

            incoming_resource += self.resource_generator.generate_resource(20, "normal",
                                                                          self.environment.resource_titles, 60, 100)


        self.store_data_incoming_resource(incoming_resource)

        self.environment.resource_pool = self.environment.resource_pool + incoming_resource

        # a = self.change_res_pipeline(self.active_scenario)
        # if a > 10 and self.active_scenario == "consume":
        #     self.active_scenario = "stable"
        # # val = input([])
        print(self.active_scenario)
        print(chr(27) + "[2J")
        self.current_sim_time += 1
        print("\n Time ********* ", self.current_sim_time)
        self.dashboard_update_full()

        self.store_data_update()

        self.plot(self.current_sim_time)


    def dashboard_update_full(self):
        print("number of resources = ", len(self.environment.resource_pool))
        # print("resources = ", self.environment.resource_pool)
        print("number of resource titles = ", len(self.environment.resource_titles))
        print("number of Fairness Requirements = ", len(self.environment.fr_pool))
        print("number of Edge FRs = ", len(self.environment.fr_builder.edges))
        return

    def plot(self, sim_time):
        # self.resource_widget.plot_adaptation(None)
        pass

        # if sim_time % 50 == 0:
        #     plotter.plot_adaptation(self.plot_data)
        #     plotter.plot_resources_per_res_title(self.environment.resource_titles, self.environment.resource_pool)

    def store_data_shopping_events(self, shopping_events):
        data = {}
        data.update({"num_shopping_events" : len(shopping_events)})
        self.statistics.update(data)

    def store_data_successful_shopping_actions(self, events):
        data = {}
        data.update({"num_successful_shopping_actions" : len(events)})
        self.statistics.update(data)

    def store_data_incoming_resource(self, incoming_res):
        data = {}
        data.update({"incoming_res" : len(incoming_res)})
        self.statistics.update(data)

    def store_data_adaptation_or_not(self, true_false):
        data = {}
        data.update({"adaptation_or_not": true_false})
        self.statistics.update(data)

    def store_data_adaptations(self, num_conflicting_items, num_conflicting_frs, num_decisions, weight):
        data = {}
        data.update({"num_conflicting_items": num_conflicting_items})
        data.update({"num_conflicting_frs": num_conflicting_frs})
        data.update({"num_decisions": num_decisions})
        data.update({"satisfied_weighted_fr": weight})

        self.statistics.update(data)

    def store_data_update(self):
        self.plot_data.append(self.statistics)


    def perform_shopping(self, shopping_events):
        needed_resources = []
        for shopping_event in shopping_events:
            needed_resources.append(shopping_event.Resource)
        temp_resource_pool = self.environment.resource_pool.copy()
        try:
            for r in needed_resources:
                temp_resource_pool.remove(r)

            conflict = False
        except ValueError:
            conflict = True
        if conflict == False:
            self.environment.resource_pool = temp_resource_pool
            self.store_data_adaptation_or_not(False)
            return shopping_events

        self.store_data_adaptation_or_not(True)

        return self.adaptation(shopping_events)

    def adaptation(self, shopping_events):
        if self.is_adaptive:
            return self.single_servent_adaptation(shopping_events)
        else:
            return self.no_adaptation(shopping_events)


    def single_servent_adaptation(self, shopping_events):
        items_and_numbers = {}
        num_conflicting_items = 0
        conflicting_frs = {}
        num_decisions = 0

        for se in shopping_events:
            availble_request = items_and_numbers.get(se.Resource)
            if availble_request is None:
                items_and_numbers.update({se.Resource: 1})
            else:
                items_and_numbers.update({se.Resource: availble_request + 1})

        resource_pool = self.environment.resource_pool
        successful_events = []

        conflicting_items = []
        for item in items_and_numbers:
            requested_amount = items_and_numbers.get(item)
            if requested_amount <= resource_pool.count(item):
                resource_pool = self.remove_numer_of_item(item, requested_amount, resource_pool)

                for se in shopping_events:
                    if se.Resource == item:
                        successful_events.append(se)

            else:
                conflicting_items.append(item)

        num_conflicting_items = len(conflicting_items)

        weight = 0
        for item in conflicting_items:
            pending_stakehoders = []
            for se in shopping_events:
                if se.Resource == item:
                    pending_stakehoders.append(se.Shopper)

            fr_pool = self.fr_builder.edges
            candidate_fr = []
            for fr in fr_pool:
                fr_res: list
                fr_res = fr.resources
                if fr_res.count(item) > 0:
                    for st in pending_stakehoders:
                        if fr.affected.count(st) > 0:
                            candidate_fr.append(fr)

            weights = self.frs_weights

            #         sort candidate frs
            sorted_fr = []
            while len(candidate_fr) > 0:
                weight = 0
                heaviest_fr = None
                for fr in candidate_fr:
                    if weights[fr] > weight:
                        heaviest_fr = fr
                sorted_fr.append(heaviest_fr)
                candidate_fr.remove(heaviest_fr)

            # do shopping based on ordered fr
            for fr in candidate_fr:
                conflicting_frs.add(fr)

            for fr in sorted_fr:
                temps_shopping_events = shopping_events
                for se in shopping_events:
                    if se.Resource == item and fr.affected.count(se.Shopper) > 0:
                        try:
                            resource_pool.remove(se.Resource)
                            temps_shopping_events.remove(se)
                            successful_events.append(se)
                            weight += weights[fr]

                        except:
                            pass
                    num_decisions +=1
                shopping_events = temps_shopping_events
        self.store_data_adaptations(num_conflicting_items,len(conflicting_frs), num_decisions, weight)

        return successful_events

    def no_adaptation_first_come_first_serve(self, shopping_events):
        pass

    def no_adaptation (self, shopping_events):
        items_and_numbers = {}
        num_conflicting_items = 0
        conflicting_frs = {}
        num_decisions = 0

        for se in shopping_events:
            availble_request = items_and_numbers.get(se.Resource)
            if availble_request is None:
                items_and_numbers.update({se.Resource: 1})
            else:
                items_and_numbers.update({se.Resource: availble_request + 1})

        resource_pool = self.environment.resource_pool
        successful_events = []

        conflicting_items = []
        for item in items_and_numbers:
            requested_amount = items_and_numbers.get(item)
            if requested_amount <= resource_pool.count(item):
                resource_pool = self.remove_numer_of_item(item, requested_amount, resource_pool)

                for se in shopping_events:
                    if se.Resource == item:
                        successful_events.append(se)

            else:
                conflicting_items.append(item)

        num_conflicting_items = len(conflicting_items)

        for item in conflicting_items:
            pending_stakehoders = []
            for se in shopping_events:
                if se.Resource == item:
                    pending_stakehoders.append(se.Shopper)

            fr_pool = self.fr_builder.edges
            candidate_fr = []
            for fr in fr_pool:
                fr_res: list
                fr_res = fr.resources
                if fr_res.count(item) > 0:
                    for st in pending_stakehoders:
                        if fr.affected.count(st) > 0:
                            candidate_fr.append(fr)

            weights = self.frs_weights

            #         sort candidate frs
            sorted_fr = []
            while len(candidate_fr) > 0:
                weight = 0
                heaviest_fr = None
                for fr in candidate_fr:
                    if weights[fr] > weight:
                        heaviest_fr = fr
                sorted_fr.append(heaviest_fr)
                candidate_fr.remove(heaviest_fr)

            # do shopping based on ordered fr
            for fr in candidate_fr:
                conflicting_frs.add(fr)

        self.store_data_adaptations(num_conflicting_items,len(conflicting_frs), 0, 0)

        return successful_events

    def remove_numer_of_item(self, item, requested_amount, resource_pool):
        temp_l = []
        for i in range(requested_amount):
            # temp_l.append(item)
            resource_pool.remove(item)
        # resource_pool.remove(temp_l)
        return resource_pool

    def creat_normal_flat_shopping_request(self, amount_per_shopper, shoppers, items):
        if shoppers == None:
            shoppers = self.environment.stakeholder_pool
        intensity = self.config.normal_dist_intensity
        result = []
        for shopper in shoppers:
            shopping_items = util.pure_normal_dist(amount_per_shopper, 0, len(items)-1, intensity)
            for shoping_item in shopping_items:
                se = ShoppingEvent()
                se.Shopper = shopper
                se.Resource = items[shoping_item]
                result.append(se)

        return result

    def creat_normal_normal_shopping_request(self, amount_per_shopper, shoppers, items):
        if shoppers == None:
            shoppers = self.environment.stakeholder_pool
        intensity = self.config.normal_dist_intensity
        result = []
        for shopper in shoppers:
            shopping_items = util.pure_normal_dist(amount_per_shopper, 0, len(items), intensity)
            for shoping_item in shopping_items:
                se = ShoppingEvent()
                se.Shopper = shopper
                se.Resource = items[shoping_item]
                result.append(se)

        return result

    def __init__(self, statistics, environment):
        normal_dist_intensity = 3.4
        self.resource_consumer = ResourceConsumer()
        self.resource_generator = ResourceGenerator(normal_dist_intensity)

        config = FRBuildConfig()
        config.set_fr_per_fr(3).set_avg_num_res(20).set_num_layer(4).set_FR_amount(20).set_or_and_ration(
            0.5).set_normal_dist_intensity(normal_dist_intensity).set_res_in_group(4).set_avg_num_restitels(6).set_time(
            0).set_st_per_fr(8)
        self.config = config

        self.is_adaptive = True

        self.environment = environment
        self.environment.prepare_resource_title(50)
        self.environment.prepare_stakeholder_title(20)
        config.set_stakeholder_pool(self.environment.stakeholder_pool)
        config.set_source_resources(self.environment.resource_titles)
        # config.resources = self.environment.resource_titles
        frbuilder = FRBuilder(config)
        self.fr_builder = frbuilder
        frbuilder.build()
        self.environment.fr_builder = frbuilder
        self.environment.fr_pool = frbuilder.nodes
        self.environment.resource_pool = self.environment.create_resource(6000, self.environment.resource_titles, 0,
                                                                          100,
                                                                          config.normal_dist_intensity)
        self.adaptation_manager = AdaptationManager(self.environment)

        self.csvwriter = CSVWriter()
        self.plot_data = statistics
        self.output = []
        self.current_sim_time = 0
        self.buff = 0
        self.active_scenario = "stable"

        self.build_frs_weights()

        # self.resource_widget = ResourceWidget()
        # self.resource_widget.set_resource_titles(self.environment.resource_titles)
        # # self.resource_widget.start()



    def create_widgets(self):
        self.resource_widget.form.mainloop()

