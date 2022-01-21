class FairnessRequirement:
    def __init__(self, parent):
        self.or_decomposition_reqs =[]
        self.and_decomposition_reqs =[]
        self.parent= parent
        self.affected =[]
        self.specifier=[]
        self.resources =[]
