from Initiator import *


def simulation(initiator):
    suppliers_model = initiator.suppliers_model
    customers_model = initiator.customers_model
    distribution_engine = initiator.distribution_engine
    environment = initiator.environment

    c = ''
    while c != 'q':
        c = input()
        suppliers_model.tick()
        for i in range(10):
            customers_model.tick()
            distribution_engine.tick()
            environment.universal_time += 1
            scenario(environment)

        print("number of items: ", len(environment.resource_stock))
        print("number of current_Req", len(environment.current_requests))
        print("number of not_refilled_stock", len(environment.not_refilled_requests))
        print("number of served requests ", len(environment.served_requests), " and  not served :",
              len(environment.not_served_requests))

        # ptint("number of produced items:", initiator.environment.)

def scenario(environment):
    if environment.universal_time == 100:
        environment.current_scenarios.append(Scenario.EAGER_CUSTOMER)
    elif environment.universal_time == 101:
        environment.current_scenarios.remove(Scenario.EAGER_CUSTOMER)





initiator = S1Initiator()
initiator.initiate()
print(initiator.environment.stakeholders)

simulation(initiator)
