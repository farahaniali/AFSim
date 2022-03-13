from Environment import Environment
from Config import *
from MyUtil import *
from Request import Request
from Resource import Resource


class CustomersModel:
    simulation_config: SimulationConfig

    def __init__(self, environment):
        self.environment = environment
        self.customers = environment.customers

    def tick(self):
        self.check_scenario(self.environment)
        chances = Util.create_random(len(self.customers), 0, 99)
        for i in range(len(self.customers)):
            c = self.customers[i]
            if chances[i] < c.chance_of_shopping:
                self.add_user_request(c)
            else:
                pass

    def add_user_request(self, customer):
        request = Request()
        request.customer = customer
        for r in customer.resources:
            request.resources.append(r)
        self.environment.current_requests.append(request)\




class CustomerGroup:
    members = []

    def __init__(self):
        pass

    def register(self, new_member):
        # need to check if it is there ?
        self.members.append(new_member)

    def unregister(self, old_member):
        self.members.remove(old_member)


class Customer:
    name = ''
    groups = []
    environment: Environment

    def __init__(self, environment, name, resources, chance_of_shopping, magnet_of_shopping):
        self.name = name
        self.resources = resources
        self.chance_of_shopping = chance_of_shopping
        self.magnet_of_shopping = magnet_of_shopping
        self.environment = environment

    def add_group(self, group: CustomerGroup):
        self.groups.append(group)
        group.register(self)

    def remove_group(self, old_group: CustomerGroup):
        self.groups.remove(old_group)
        old_group.unregister(self)


class CustomerGenerator:
    available_customers = []

    def __init__(self, environment, num_stakeholder):
        self.environment = environment
        self.create_customer(num_stakeholder)

    def create_customer(self, num):
        for i in range(num):
            name = "customer_" + str(i)
            st = Customer(self.environment, name, [], 0, 0)
            self.available_customers.append(st)

    def assign_resource_normally(self, resource_types, shopping_per_cycle_per_user, chance):
        customers = self.available_customers
        ids = Util.create_norm_dist(len(customers), 1, shopping_per_cycle_per_user * 2, intensity=3.4)
        i = 0
        for c in customers:
            res_ids = Util.create_norm_dist(ids[i], 0, len(resource_types) - 1, intensity=3.4)
            for r in res_ids:
                c.resources.append(Resource(resource_types[r]))
                c.chance_of_shopping = chance
            i += 1

# class Customer:
#     def __init__(self, name, resources, chance_of_shopping):
#         self.name = name
#         self.resources = resources
#         self.chance_of_shopping = chance_of_shopping
#
#     def do(self):
#         pass
