from enum import Enum

from Resource import ResourceType

from Environment import Environment


class Scenario(Enum):
    NORMAL_STOCK = 1
    EAGER_CUSTOMER = 2
    LOW_STOCK = 4
    NORMAL_CUSTOMER = 4
    NO_ADAPTATION = 5


class SimulationConfig:
    resources_types: []
    environment: Environment
    current_scenario: []
    re_stock_period = 10
