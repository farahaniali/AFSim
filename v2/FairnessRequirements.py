class FairnessRequirement:
    parent = None
    name = ''


class Operation:
    perform: bool


class OperationalFarinessRequirement:
    operation: Operation
    resource_groups = []
    stakeholder_groups = []

    def __init__(self, operation):
        self.operation = operation

    def add_resources(self, groups):
        self.resource_groups.append(groups)

    def add_stakeholder_group(self, groups):
        self.stakeholder_groups.append(groups)



