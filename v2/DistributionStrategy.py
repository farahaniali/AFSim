from Environment import *
from FairnessRequirements import *
from Request import *
from MyUtil import *


def is_possible(resources, request):
    res = request.resources
    temp_res = resources.copy()
    for r in res:
        if Util.remove(r, temp_res):
            pass
        else:
            return False
    return True

class DistributionStrategy:
    def __init__(self, environment: Environment):
        self.environment = environment

    def do(self, request: []) -> []:
        pass


class FIFOSingleStrategy(DistributionStrategy):
    def __init__(self, environment: Environment):
        super().__init__(environment)

    def do(self, requests: []) -> []:
        environment = self.environment
        result_reqs = []
        for r in requests:
            temp_req = Request()
            temp_req.customer = r.customer
            temp_req.resources = r.resources.copy()
            for res  in r.resources:
                if Util.remove(res, environment.resource_stock):
                    pass
                else:
                    Util.remove(res, temp_req.resources)
            result_reqs.append(temp_req)


class FIFOStrategy(DistributionStrategy):
    def __init__(self, environment: Environment):
        super().__init__(environment)

    def do(self, requests: []) -> []:
        environment = self.environment
        result_reqs = []
        for r in requests:
            if is_possible(environment.resource_stock,r):
                result_reqs.append(r)
                for res in r.resources:
                    Util.remove(res, environment.resource_stock)

        return  result_reqs


class UserPriorityStrategy(DistributionStrategy):
    def __init__(self, environment: Environment):
        super().__init__(environment)

    def do(self, request: []) -> []:
        pass


class LessDemandingUserStrategy(DistributionStrategy):
    def __init__(self, environment: Environment):
        super().__init__(environment)

    def do(self, request: []) -> []:
        pass


class RoundRobinStrategy(DistributionStrategy):
    def __init__(self, environment: Environment):
        super().__init__(environment)

    def do(self, request: []) -> []:
        pass


class FRStrategy(DistributionStrategy):
    def __init__(self, environment: Environment, fairness_requirements: [FairnessRequirement]):
        super().__init__(environment)
        self.fairness_requirements = fairness_requirements

    def do(self, request: []) -> []:
        pass
