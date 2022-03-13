from Resource import Resource


class Environment:
    resource_stock = []
    stakeholders = []
    current_scenarios = []
    customers = []
    suppliers = []
    current_requests = []
    served_requests = []
    not_refilled_requests = []
    not_served_requests = []
    universal_time = 0

    def remove_resource(self, resource):
        if self.resource_stock.index(resource) > 0:
            self.resource_stock.remove(resource)
            return True
        else:
            return False

    def add_scenario(self, scenario):
        return self.current_scenarios.append(scenario)

    def remove_scenario(self, scenario):
        return self.current_scenarios.remove(scenario)

    def add_resource(self, resource: Resource):
        self.resource_stock.append(resource)
        return

    def add_resources(self, resources):
        self.resource_stock += resources
        return

    def add_stakeholder(self, stakeholder):
        if self.stakeholders.count(stakeholder) > 0:
            return False
        self.stakeholders.append(stakeholder)
        return True

    def add_stakeholders(self, stakeholder):
        for st in stakeholder:
            self.add_stakeholder(st)

    def remove_stakeholder(self, stakeholder):
        self.stakeholders.append(stakeholder)

