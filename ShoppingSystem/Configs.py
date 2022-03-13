
class FRStakeholderConfig:
    def __init__(self, **kwargs):
        self.number_of_st_per_fr = 10
        self.__dict__.update(kwargs)


class FRBuildConfig:
    avg_num_of_res = 5
    avg_num_of_restitle = 2
    res_in_group = 1
    normal_dist_intensity = 3.4
    fr_per_fr = 5
    or_to_and_ratio = 0.5
    num_layers = 4
    fr_amount = 50
    avg_st_per_fr = 3



    def __init__(self):
        self.resources = []
        self.stakeholders = []
        self.time = 0
        self.resource_output_offset = 1
        self.identical_in_out = True
        self.resource_fr_connection_style = "normal"

    def set_resource_output_offset(self, offset):
        self.resource_output_offset = offset
        return self

    def set_stakeholder_pool(self, stakeholders):
        self.stakeholders = stakeholders
        return self

    def set_res_fr_connection_style(self, style):
        self.resource_fr_connection_style = style
        return  self

    def set_identical_in_out(self, identicality):
        self.identical_in_out = identicality
        return self

    def set_source_resources(self, resources):
        self.resources = resources
        return self

    def set_time(self,time):
        self.time = time
        return self

    def set_st_per_fr(self, st_per_fr):
        self.avg_st_per_fr = st_per_fr
        return self

    def set_avg_num_restitels(self, avg_num_of_restitle):
        self.avg_num_of_restitle = avg_num_of_restitle
        return self

    def set_avg_num_res(self, avg_num_of_res):
        self.avg_num_of_res = avg_num_of_res
        return self

    def set_res_in_group(self, res_in_group):
        self.res_in_group = res_in_group
        return self

    def set_normal_dist_intensity(self, intensity):
        self.normal_dist_intensity = intensity
        return self

    def set_num_layer(self, num_layers):
        self.num_layers = num_layers
        return self

    def set_or_and_ration(self, or_to_and_ration):
        self.or_to_and_ratio = or_to_and_ration
        return self

    def set_fr_per_fr(self, fr_per_fr):
        self.fr_per_fr = fr_per_fr
        return self

    def set_FR_amount(self, fr_amount):
        self.fr_amount = fr_amount
        return self
