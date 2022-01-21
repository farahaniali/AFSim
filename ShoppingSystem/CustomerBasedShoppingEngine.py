from ShoppingSystem.Adaptation import AdaptationManager
from ShoppingSystem.Configs import FRBuildConfig
from ShoppingSystem.EnvironmentModel import EnvironmentModel
from ShoppingSystem.FRModel import FRNode
from ShoppingSystem.FRModel import FRBuilder
from ShoppingSystem.MyUtil import Util as util
from ShoppingSystem.MyUtil import Plotter as plotter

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
    Shopper: ""
    Resource: ""

class CustomerBasedShoppingEngine:
    def create_random_list_shopper(self,stakeholder_pool, percentage):
        rnd_nums = util.create_random(int(stakeholder_pool*percentage/100)+1, 0,len(stakeholder_pool)-1)
        result =[]
        for num in rnd_nums:
            result.append(stakeholder_pool[num])
        return result


    def simulation_tick(self):

        self.dashboard_update()
        val = input([])
        while val != "e":
            # self.pipeline()

            shoppers = self.creat_random_list_shopper(self.environment.stakeholder_pool,10)
            shopping_events = self.creat_normal_flat_shopping_request(20,shoppers,self.environment.resource_titles)
            successful_event = self.perform_shopping(shopping_events)

            incoming_resource = self.resource_generator.generate_resource(len(successful_event),"normal",self.environment.resource_titles,0,100)
            self.environment.resource_pool.append(incoming_resource)

            # a = self.change_res_pipeline(self.active_scenario)
            # if a > 10 and self.active_scenario == "consume":
            #     self.active_scenario = "stable"
            # # val = input([])
            print(chr(27) + "[2J")
            self.current_sim_time += 1
            print("\n Time ********* ", self.current_sim_time)
            self.dashboard_update_full()
            self.log()
        return

    def perform_shopping(self, shopping_events):
        needed_resources = []
        for shopping_event in shopping_events:
            needed_resources.append(shopping_event.resource)
        temp_resource_pool = self.environment.resource_pool.copy()
        try:
            temp_resource_pool.remove(needed_resources)
            conflict = False
        except ValueError:
            conflict = True
        if conflict == False:
            self.environment.resource_pool = temp_resource_pool
            return len(needed_resources) , shopping_events

        return self.adaptation(shopping_events)

    def adaptation(self, shopping_events):
        self.single_servent_adaptation(shopping_events)


    def single_servent_adaptation(self, shopping_events):
        items_and_numbers = {}
        for se in shopping_events:
            availble_request = items_and_numbers.get(se.Resources)
            if availble_request is None:
                items_and_numbers.update({se.Resource:1})
            else:
                items_and_numbers.update({se.Resource:availble_request+1})

        resource_pool = self.environment.resource_pool

        conflicting_items = []
        for item in items_and_numbers:
            requested_amount = items_and_numbers.get(item)
            if requested_amount <= resource_pool.count(item):
                resource_pool = self.remove_numer_of_item(item, requested_amount, resource_pool)

                successful_events = []
                for se in shopping_events:
                    if se.Resource == item:
                        successful_events.append(se)

            else:
                conflicting_items.append(item)

        for item in conflicting_items:
            pending_stakehoders = []
            for se in shopping_events:
                if se.Resource == item:
                    pending_stakehoders.append(se.Shopper)

            candidate_fr = []
            for fr in self.environment.fr_pool:
                fr_res : list
                fr_res = fr.resources
                if fr_res.count(item) > 0:
                    for st in pending_stakehoders:
                        if fr.affected.count(st) > 0:
                            candidate_fr.append(fr)

    #         sort candidate frs
            sorted_fr = []
            while len(candidate_fr) > 0:
                weight = 0
                heaviest_fr = None
                for fr in candidate_fr:
                    if fr.weight > weight:
                        heaviest_fr = fr
                sorted_fr.append(heaviest_fr)
                candidate_fr.remove(heaviest_fr)

            # do shopping based on ordered fr
            for fr in sorted_fr:
                temps_shopping_events = shopping_events
                for se in shopping_events:
                    if se.Resource == item and fr.affected.count(se.shoppper) > 0:
                        try:
                            resource_pool.remove(se.Resource)
                            temps_shopping_events.remove(se)
                            successful_events.append(se)
                        except:
                            pass
                shopping_events = temps_shopping_events
        return successful_events







    def remove_numer_of_item(self, item, requested_amount, resource_pool):
        temp_l = []
        for i in range(requested_amount):
            temp_l.append(item)
        resource_pool.remove(temp_l)
        return resource_pool





    def creat_normal_flat_shopping_request(self, amount_per_shopper, shoppers, items):
        if shoppers == None:
            shoppers = self.environment.stakeholder_pool
        intensity = self.config.normal_dist_intensity
        result = []
        for shopper in shoppers:
            shopping_items = util.pure_normal_dist(amount_per_shopper, 0, len(items), intensity)
            for shoping_item in shopping_items:
                se = ShoppingEvent()
                se.Shopper = shopper
                se.Resources = items[shoping_item]
                result.append(se)

        return  result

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
                se.Resources = items[shoping_item]
                result.append(se)

        return result

    def __init__(self):
        normal_dist_intensity = 3.4
        self.resource_consumer = ResourceConsumer()
        self.resource_generator = ResourceGenerator(normal_dist_intensity)

        config = FRBuildConfig()
        config.set_fr_per_fr(3).set_avg_num_res(20).set_num_layer(4).set_FR_amount(20).set_or_and_ration(
            0.5).set_normal_dist_intensity(normal_dist_intensity).set_res_in_group(4).set_avg_num_restitels(6).set_time(0)
        self.config = config
        self.environment = EnvironmentModel(normal_dist_intensity)
        self.environment.prepare_resource_title(50)
        self.environment.prepare_stakeholder_title(20)
        config.set_source_resources(self.environment.resource_titles)
        # config.resources = self.environment.resource_titles
        frbuilder = FRBuilder(config)
        self.fr_builder = frbuilder
        frbuilder.build()
        self.environment.fr_builder = frbuilder
        self.environment.fr_pool = frbuilder.nodes
        self.environment.resource_pool = self.environment.create_resource(6000, self.environment.resource_titles, 0, 100,
                                                                          config.normal_dist_intensity)
        self.adaptation_manager = AdaptationManager(self.environment)

        self.csvwriter = CSVWriter()
        self.plot_data = []
        self.output = []
        self.current_sim_time = 0
        self.buff = 0
        self.active_scenario = "stable"

    def tick(self):
        self.current_sim_time = 0
        self.active_scenario = "consume"
        self.dashboard_update()
        val = input([])
        while val != "e":
            # self.pipeline()

            a = self.change_res_pipeline(self.active_scenario)
            if a > 10 and self.active_scenario == "consume":
                self.active_scenario = "stable"
            # val = input([])
            print(chr(27) + "[2J")
            self.current_sim_time += 1
            print("\n Time ********* ", self.current_sim_time)
            self.dashboard_update_full()
            self.log()
        return

    def apply_fairness_requirements(self, frs: list):
        resource_pool = self.environment.resource_pool
        for fr in frs:
            try:
                resource_pool -= fr.resources
                resource_pool += fr.output_resource
            except ValueError:
                exit (-501)

    def find_greedy_list_of_frs(self, frs: list) -> list:
        resource_pool = self.environment.resource_pool.copy()
        result = []
        for fr in frs:

            temp_pool = resource_pool.copy()
            flag = False

            try:
                temp_pool -= fr.resources
            except ValueError:
                continue
            result.append(fr)
            resource_pool = temp_pool
        return result


    def change_res_pipeline(self, scenario : str):
        flag = True
        return_val = True
        res = self.adaptation_manager.find_conflicts()
        self.adaptation_manager.apply_fr(res)
        self.plot_data.append(res)



        if scenario == "consume":
            rand = util.create_random(2, 0, 100)
            self.resourc_pipeline_xy_percent(rand[0], rand[1], 0, 40, 0, 100)
            self.resourc_pipeline_xy_percent(rand[0], rand[1], 60, 100, 0, 100)
        if scenario == "stable":
            rand = util.create_random(2, 0, 100)
            self.resourc_pipeline_xy_percent(rand[0], rand[1], 0, 100, 0, 100)
            rand = util.create_random(2, 0, 100)
            self.resourc_pipeline_xy_percent(rand[0], rand[1], 0, 100, 0, 100)


        if self.current_sim_time ==100:
            plotter.plot_resources_per_res_title(self.environment.resource_titles, self.environment.resource_pool)

        if self.current_sim_time % 50 == 0:
            plotter.plot_resources_per_res_title(self.environment.resource_titles, self.environment.resource_pool)
            plotter.plot_onward(self.plot_data)

        return len(res.get("int_shared_res"))

    def generate(self):
        low =0
        if self.current_sim_time > 20:
            low = 30
        rand = int(util.create_random(5, 1, 20)[0])
        self.generate_res(rand, "normal", low, 100)

    def consume(self):
        rand = int(util.create_random(5, 1, 20)[0])
        self.consume_res(rand, 0, 100)

    def generate_res(self, amount, dist, lower_bound, upper_bound):
        added_resources = self.environment.create_resource(amount, self.environment.resource_titles, lower_bound,
                                                           upper_bound, self.config.normal_dist_intensity)
        self.environment.resource_pool += added_resources
        return

    def consume_res(self, amount, lower_bound, upper_bound):
        self.resource_consumer.consume_uniform(self.environment.resource_pool, amount, self.environment.resource_titles,
                                               lower_bound, upper_bound)
        return

    def adapt(self):
        return

    def dashboard_update(self):
        print("number of resources = ", len(self.environment.resource_pool))
        print("number of resource titles = ", len(self.environment.resource_titles))
        print("number of Fairness Requirements = ", len(self.environment.fr_pool))
        return

    def dashboard_update_full(self):
        print("number of resources = ", len(self.environment.resource_pool))
        # print("resources = ", self.environment.resource_pool)
        print("number of resource titles = ", len(self.environment.resource_titles))
        print("number of Fairness Requirements = ", len(self.environment.fr_pool))
        print("number of Edge FRs = ", len(self.environment.fr_builder.edges))
        return

    def add_newly_configured_fairness_req(self, amount, res_low_perc, res_up_perc, output_offset , fr_per_fr, avg_num_res , conf_layer, implement_level):
        oldconfig =self.config
        resources = self.environment.resource_titles
        temp_low = util.percentify(len(resources), res_low_perc)
        temp_up = util.percentify(len(resources), res_up_perc)
        resources = resources[int(temp_low):int(temp_up)]
        newconfig = FRBuildConfig()
        newconfig.set_fr_per_fr(fr_per_fr).set_avg_num_res(avg_num_res)\
            .set_num_layer(conf_layer).set_FR_amount(amount).set_or_and_ration(oldconfig.or_to_and_ratio)\
            .set_normal_dist_intensity(oldconfig.normal_dist_intensity)\
            .set_res_in_group(oldconfig.res_in_group).set_avg_num_restitels(oldconfig.avg_num_of_restitle)\
            .set_source_resources(resources).set_time(self.current_sim_time)\
            .set_resource_output_offset(output_offset)\
            .set_identical_in_out(False)
        self.add_fariness_req_from_conf(newconfig, implement_level)

    def add_similar_fairness_req(self, amount, layers, level):
        oldconfig =self.config
        newconfig = FRBuildConfig()
        newconfig.set_fr_per_fr(oldconfig.fr_per_fr).set_avg_num_res(oldconfig.avg_num_of_res)\
            .set_num_layer(layers).set_FR_amount(amount).set_or_and_ration(oldconfig.or_to_and_ratio)\
            .set_normal_dist_intensity(oldconfig.normal_dist_intensity)\
            .set_res_in_group(oldconfig.res_in_group).set_avg_num_restitels(oldconfig.avg_num_of_restitle)\
            .set_source_resources(oldconfig.resources).set_time(self.current_sim_time)\
            .set_identical_in_out(True)
        self.add_fariness_req_from_conf(newconfig, level)

    def add_fariness_req_from_conf(self, newconfig: FRBuildConfig, level):
        new_frbuilder = FRBuilder(newconfig)
        new_frbuilder.build()
        self.fr_builder.attach_child_tree(new_frbuilder.nodes, level)

    def remove_fairness_req_by_level(self, level):
        self.fr_builder.remove_by_level(level)

    def remove_fairness_req_percent(self, perc):
        self.fr_builder.remove_by_percent(perc)

    def log(self):
        self.csvwriter.write(self.output)
        self.output = []

    def implement_scenario(self, type):
        if type == "normal":
            return self.normal_scenario()
        if type == "aggressive":
            return self.fr_aggressive_scenario()

    def fr_aggressive_scenario(self):
        if self.current_sim_time == 0:
            return
        if self.current_sim_time % 5000 == 0:
            self.remove_fairness_req_by_level(3)

        # if self.current_sim_time % 30 == 0:
        #     self.remove_fairness_req_percent(30)

        if self.current_sim_time % 300 == 0:
            self.add_similar_fairness_req(5, 2, 2)
        if self.current_sim_time % 100 == 0:
            self.add_newly_configured_fairness_req(5,0,30,0.2,self.config.fr_per_fr,40,
                                                   3, 2)

    def normal_scenario(self):
        if self.current_sim_time % 5000 == 0:
            self.remove_fairness_req_by_level(2)

        if self.current_sim_time % 700 == 0:
            self.add_similar_fairness_req(5, 3, 2)
        if self.current_sim_time % 200 == 0:
            self.add_newly_configured_fairness_req(20,0,20,1,self.config.fr_per_fr,40,
                                                   3, 2)

    def apply_fr(self, strategy: str):
        deleted_res = 0
        added_res = 0
        resource_pool = self.environment.resource_pool
        fr_pool = self.environment.fr_pool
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

            if shortage_flag == True:
                continue
            resource_pool += fr.output_resource
            deleted_res += len(fr.resources)
            added_res += len(fr.output_resource)

        self.buff += added_res
        self.buff -= deleted_res
        print("Unsatisfied Req: ", len(shortage))
        print("Unsatisfied Req: %", len(shortage) *100 / len(fr_pool))
        print("Buff:  ", self.buff)

        print("Added ", added_res, " Delleted ", deleted_res, " in ", len(fr_pool) - len(shortage), " frs out of ",
              len(fr_pool))


        return len(shortage), shortage


    def pipeline(self):

        scenario = "normal"
        scenario = "aggressive"
        self.generate()
        self.consume()
        # self.find_conflicts()
        self.apply_fr("intelligent")
        # self.cleansing()

        self.implement_scenario("aggressive")
        pass


    def resourc_pipeline_xy_percent(self, amount_gen, amount_consume, x_gen, y_gen, x_cons, y_cons):
        res = self.resource_generator.normal_generator(amount_gen , self.environment.resource_titles, x_gen, y_gen)
        self.environment.resource_pool += res
        self.resource_consumer.consume_uniform(self.environment.resource_pool, amount_consume, self.environment.resource_titles, x_cons, y_cons)




    def cleansing(self):
        delete_node = []
        if self.current_sim_time %10 ==0:
            for n in self.fr_builder.nodes:
                if len(n.or_child) ==0 and len (n.and_child) == 0 and len(n.resources) == 0 and len(n.output_resource) ==0:
                    delete_node.append(n)
            for n in delete_node:
                self.fr_builder.delete_fr_from_tree(n)

        pass




