from Config import *
from MyUtil import *


class Supplier:
    name = ''

    def __init__(self, name):
        self.name = name
        self.resources = []

    def supply(self, needed_resources):
        resource_capability = self.resources.copy()
        temp_needed_resources = needed_resources.copy()
        result = []
        for res in temp_needed_resources:
            if Util.remove(res, resource_capability):
                Util.remove(res, needed_resources)
                result.append(res)
        return result


    # def add_group(self, group: StakeholderGroup):
    #     self.groups.append(group)
    #     group.register(self)
    #
    # def remove_group(self, old_group: StakeholderGroup):
    #     self.groups.remove(old_group)
    #     old_group.unregister(self)

class SuppliersModel:
    simulation_config: []

    def __init__(self, environment):
        self.environment = environment
        self.suppliers = environment.suppliers

    def tick(self):
        current_sim_scenarios = self.environment.current_scenarios

        if current_sim_scenarios.count(Scenario.NORMAL_STOCK) > 0:  self.normal_supply()


    def normal_supply(self):
        environment = self.environment
        if environment.universal_time > 0 and environment.universal_time % 10 == 0:
            pass
        else:
            return

        needed_resources = []
        for r in environment.not_refilled_requests:
            needed_resources += r.resources

        supply = []
        for s in self.suppliers:
            supply += s.supply(needed_resources)

        environment.resource_stock += supply

        num_supply = len(supply)
        for req in environment.not_refilled_requests:
            temp_resources = req.resources.copy()
            for r in temp_resources:
                if Util.remove(r, supply):
                    Util.remove(r, req.resources)
        temp_request = environment.not_refilled_requests.copy()
        for req in temp_request:
            if len(req.resources) == 0:
                environment.not_refilled_requests.remove(req)

        print("supplied ", num_supply, "number of resources.")
        print("couldn't find supplier for: ", len(needed_resources), "number of resources.")


class SupplierBehaviour:
    def __init__(self, config):
        self.simulation_config = config

    def do(self, simulation_time):
        pass


class NormalSupplierBehaviour(SupplierBehaviour):
    def do(self, simulation_time):
        pass


class LowStockSupplierBehaviour(SupplierBehaviour):
    def do(self, simulation_time):
        pass
