from ShoppingSystem.Configs import FRBuildConfig
from ShoppingSystem.MyUtil import Util as util
from ShoppingSystem.MyUtil import LabelGen as lg


class ResourceGenerator:
    def __init__(self, intensity):
        self.intensity = intensity

    def generate_labels(self, x):
        res = []
        labels = lg.create_list(x)
        return labels

    def generate_resource(self, num_resource, dist, resource_title, lower_bound_percent, higher_bound_percent):
        if dist == "normal":
            return self.normal_generator(num_resource,resource_title,lower_bound_percent,higher_bound_percent)
        elif dist == "poisson":
            return self.poisson_generator(num_resource,resource_title,lower_bound_percent,higher_bound_percent)
        elif dist == "uniform":
            return self.uniform_generator(num_resource,resource_title,lower_bound_percent,higher_bound_percent)

    def normal_generator(self, num_resource, resource_title, lower_bound_percent, higher_bound_percent):
        result = []
        lower_bound = util.percentify(len(resource_title), lower_bound_percent)
        higher_bound = util.percentify(len(resource_title),higher_bound_percent)
        rands = util.pure_normal_dist(num_resource,lower_bound,higher_bound-1, self.intensity)
        for i in range(num_resource):
            result.append(resource_title[rands[i]])

        return result

    def poisson_generator(self, num_resource, resource_title, lower_bound_percent, higher_bound_percent):
        pass

    def uniform_generator(self , num_resource, resource_title, lower_bound_percent, higher_bound_percent):
        pass


class ResourceConsumer:
    def consume(self, resource_pool, num_resource, dist, resource_title, lower_bound_percent, higher_bound_percent):
        if dist == "uniform":
            self.consume_uniform(self, resource_pool, num_resource, resource_title, lower_bound_percent,
                                 higher_bound_percent)
        return

    def consume_uniform(self, resource_pool: list, num_resource, resource_title, lower_bound_percent,
                        higher_bound_percent):
        for i in range(num_resource):
            lower_bound = util.percentify(len(resource_pool), lower_bound_percent)
            higher_bound = util.percentify(len(resource_pool) - 1, higher_bound_percent)
            rands = util.create_random(1, lower_bound, higher_bound)
            resource_pool.pop(rands[0])

    def consume_uniform_with_miss(self, resource_pool: list, num_resource, resource_title, lower_bound_percent,
                                  higher_bound_percent):
        result = []
        lower_bound = util.percentify(len(resource_title), lower_bound_percent)
        higher_bound = util.percentify(len(resource_title)-1,higher_bound_percent)
        rands = util.create_norm_dist(num_resource,lower_bound,higher_bound-1, self.intensity)
        for i in range(num_resource):
            result.append(resource_title[rands[i]])

        self.environment.remove_resources_by_list(result)




class ResourceModifier:
    def modify(self, resources, percent):
        return
