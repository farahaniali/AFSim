from DistributionStrategy import *
from Environment import *
from FairnessRequirements import *
from Resource import *
from MyUtil import *
from v2.Config import Scenario


class DistributionEngine:
    environment: Environment
    active_strategies: []

    def __init__(self, environment):
        self.environment = environment
        self.active_strategies = []

    def is_possible(self, requests: list):
        res = []
        for r in requests:
            res += r.resources
        temp_res = self.environment.resource_stock.copy()
        for r in res:
            if Util.remove(r, temp_res):
                pass
            else:
                return False
        return True

    def tick(self):
        if self.is_possible(self.environment.current_requests):
            self.process(self.environment.current_requests)
        else:
            self.adaptation(self.environment.current_requests)

    def process(self, requests):
        process_requests = []
        for req in requests:
            for res in req.resources:
                Util.remove(res, self.environment.resource_stock)
            process_requests.append(req)
        self.environment.not_refilled_requests += process_requests
        self.environment.served_requests += process_requests
        self.environment.current_requests = []


    def adaptation(self, requests):
        if self.environment.current_scenarios.count(Scenario.NO_ADAPTATION) > 0:
            self.environment.not_served_requests += self.environment.current_requests
            self.environment.current_requests = []
        else:
            strategy = self.active_strategies[0]
            reqs = strategy.do(requests)
            self.distribution_implementation(reqs)


        print("\n\n adaptation")

    def distribution_implementation(self,reqs):
        temp_req = self.environment.current_requests.copy()
        for req in self.environment.current_requests:
            if reqs.count(req) >0:
                pass
            else:
                temp_req.remove(req)
        self.environment.served_requests += reqs
        self.environment.not_served_requests += temp_req
        self.environment.current_requests = []

    def store_data(self):
        pass
