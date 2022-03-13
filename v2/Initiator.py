from Environment import *
from Stakeholder import *
from Resource import *
from DistributionEngine import *
from DistributionStrategy import *
from CustomersModel import *
from SuppliersModel import *


class Initiator:
    def __init__(self):
        self.environment = Environment()
        self.distribution_engine = None
        self.resource_generator = None
        self.customers_generator = None
        self.supplier_generator = None

    def initiate(self):
        pass


class S1Initiator(Initiator):
    def __init__(self):
        super().__init__()

    def initiate(self):
        self.create_resources(100, 10000)
        self.create_customers(100, 5, 8)
        self.create_supplier(20)
        self.assign_resources_to_suppliers(5)
        self.create_distribution_engine()
        self.assign_distribution_strategy()
        self.create_customers_model()
        self.create_suppliers_model()
        self.set_scenarios()

    def create_resources(self, res_type, res_num):
        self.resource_generator = ResourceGenerator(res_type)
        self.environment.resource_generator = self.resource_generator
        temp_res = self.resource_generator.create_normal_random_resources(res_num)
        self.environment.add_resources(temp_res)

    def create_customers(self, customer_num, shopping_per_cycle, chance_to_shop):
        self.customers_generator = CustomerGenerator(self.environment, customer_num)
        self.customers_generator.assign_resource_normally(self.resource_generator.available_resource_types, shopping_per_cycle, chance_to_shop)
        self.environment.stakeholder_generator = self.customers_generator
        self.environment.customers = self.customers_generator.available_customers

    def create_distribution_engine(self):
        self.distribution_engine = DistributionEngine(self.environment)

    def assign_distribution_strategy(self):
        dist_strategy = [FIFOStrategy(self.environment),
                         LessDemandingUserStrategy(self.environment),
                         UserPriorityStrategy(self.environment),
                         RoundRobinStrategy(self.environment)]

        for ds in dist_strategy:
            self.distribution_engine.active_strategies.append(ds)

    def create_supplier(self, num_supp):
        for i in range(num_supp):
            s = Supplier("supplier_"+str(i))
            self.environment.suppliers.append(s)

    def assign_resources_to_suppliers(self, num_res_per_supplier):
        resources_dict = {}
        resources = []
        for c in self.environment.customers:
            for r in c.resources:
                resources_dict.update({r.type: resources_dict.get(r.type, 0)+1})
                resources.append(r.type)
        suppliers = self.environment.suppliers
        all_resources = self.resource_generator.available_resource_types

        for i in range(len(all_resources)):
            current_supplier = suppliers[int(i/num_res_per_supplier)]
            num = resources_dict.get(all_resources[i], 0)
            for k in range(num):
                current_supplier.resources.append(Resource(all_resources[i]))


    def create_customers_model(self):
        self.customers_model = CustomersModel(self.environment)

    def create_suppliers_model(self):
        self.suppliers_model = SuppliersModel(self.environment)

    def set_scenarios(self):
        self.environment.current_scenarios.append(Scenario.NORMAL_STOCK)