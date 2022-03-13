import numpy as np
from numpy.random import default_rng
import matplotlib.pyplot as plt
import time
import csv

class CSVWriter:
    def __init__(self, **kwargs):
        self.file_name = "output/" + str(time.time()) + ".csv"
        self.conf = "w"
        self.__dict__.update(kwargs)
        self.file = open(self.file_name, self.conf)
        self.writer = csv.writer(self.file)


    def write(self, data):
        self.writer.writerow(data)



class LabelGen:
    @staticmethod
    def modding(number, bas):
        result = []
        if number == 0:
            result.append(0)
        while number > 0:
            remainder = number % bas
            result.append(remainder)
            number = int(number / bas)

        result.reverse()
        return result

    @staticmethod
    def create_list(number):
        res = []
        for n in range(number):
            li = LabelGen.modding(n, 26)
            str = ""
            for i in li:
                str = str + chr(int(i) + 97)
            res.append(str)

        return res

class Util:
    @staticmethod
    def percentify(number, percent):
        if percent == 0:
            return 0
        return (number * percent) / 100

    @staticmethod
    def create_poisson_dist(amount, average):
        rng = default_rng()
        res = rng.poisson(average, amount)
        return res

    @staticmethod
    def divid_into_half(input: list):
        inputlen = len(input)
        rng = default_rng()
        res1 = []
        res2 = []
        rand = rng.uniform(1,100,inputlen).tolist()
        for i in range(inputlen):
            if rand[i] > 50:
                res1.append(input[i])
            else:
                res2.append(input[i])
        return res1, res2





    @staticmethod
    def pure_normal_dist(amount, low, up, intensity):
        if up-low < 1:
            result =[]
            for i in range(amount):
                result.append(low)
            return result
        avg = (low + up) / 2
        sig = (up - low) / intensity
        # sig = intensity * sig
        rng = default_rng()
        res = []
        i = 0
        while i < amount:
            rand = rng.normal(avg,sig, 1).tolist()[0]
            if rand - int(rand) >0.5:
                num = int(rand)+1
            else:
                num = int(rand)

            if num < low or num > up:
                pass
            else:
                i += 1
                res.append(num)
        return res


    @staticmethod
    def create_norm_dist(amount, low, up, intensity):

        if up-low < 1:
            result =[]
            for i in range(amount):
                result.append(low)
            return result
        avg = (low + up) / 2
        sig = (up - low) / intensity
        # sig = intensity * sig
        rng = default_rng()


        res = rng.normal(avg, sig, amount).tolist()
        result = Util.caps_num(res,int(low),int(up))
        return result

    @staticmethod
    def create_normal_dist(amount, low, up, intensity):
        avg = (low + up) / 2
        sig = (up - low) / 6
        sig = intensity * sig
        rng = default_rng()
        res = rng.normal(avg-0.5, sig, amount).tolist()
        result = []
        for r in res:
            if (r-int(r)) < 0.5:
                r2 = int(r)
            else:
                r2 = int(r)+1
            t = r2
            if r2 < low:
                t = int(low)
            if r2 > up-1:
                t = int(up-1)
            result.append(t)

        return result

    @staticmethod
    def caps_num(list_num_group_res, down_size, up_size):
        result = []
        for num in list_num_group_res:
            if num - int(num) > 0.5:
                inum = int(num)+1
            else:
                inum = int(num)
            if inum > up_size:
                inum = up_size
            if inum < down_size:
                inum = down_size
            result.append(inum)

        return result

    @staticmethod
    def create_random(amount, low, high):
        result = []
        if amount == 0:
            return result
        rng = default_rng()
        result = rng.uniform(low,high, amount).tolist()
        result = Util.caps_num(result,low,high)
        return result

class Plotter():
    @staticmethod
    def plot_resources_per_res_title(resource_titles: list, resource_pool: list):
        for title in resource_titles:
            plt.bar(title, resource_pool.count(title))

        plt.show()

    @staticmethod
    def plot_onward(data: dict):

        plt1 = plt.subplot(2, 2, 1)
        plt2 = plt.subplot(2, 2, 2)
        plt3 = plt.subplot(2, 2, 3)
        i = 0
        ids =[]
        resource_conflicts = []
        shortage = []
        int_shortage = []
        greedy =[]
        max_num = []
        weighted =[]
        weight_numbered = []
        weight_weighted = []
        for d in data:
            ids.append(i)
            resource_conflicts.append(len(d["shared_res_titles"]))
            shortage.append(len(d["shared_res"]))
            int_shortage.append(len(d["int_shared_res"]))
            greedy.append(len(d["greedy_satisfied_frs"]))
            max_num.append(len(d["max_num_satisfied_frs"]))
            weighted.append(len(d["num_weighted_satisfied_frs"]))
            weight_weighted.append(d["weight_weighted"])
            weight_numbered.append(d["weight_numbered"])
            i += 1

        # plt.plot(ids,resource_conflicts)

        plt1.plot(ids, weighted, label="Adaptive Fairness FRs")
        plt1.plot(ids, max_num, label="Maximum number of FRs")
        plt1.plot(ids, greedy, label="Greedy FRs")
        plt1.legend()

        plt2.plot(ids, weight_weighted, label="Weight Adaptive Fairness")
        plt2.plot(ids, weight_numbered, label="Weight Maximum Number of FRs")
        plt2.legend()

        plt3.plot(ids, shortage, label="Greedy Shortage")
        plt3.plot(ids, int_shortage, label="Intelligent Shortage")
        plt3.legend()

        plt.show()

    @classmethod
    def plot_adaptation(cls, plot_data):
        plt1 = plt.subplot(2, 2, 1)
        plt2 = plt.subplot(2, 2, 2)
        plt3 = plt.subplot(2, 2, 3)
        plt4 = plt.subplot(2, 2, 4)
        i = 0
        ids = []
        num_resource_conflicts = []
        num_conflicting_frs = []
        num_decisions = []
        num_successful_shopping_actions = []
        num_shopping_actions = []
        satisfied_weighted_fr=[]
        num_incoming_res = []

        for d in plot_data:
            ids.append(i)
            if d["adaptation_or_not"] == True:
                num_resource_conflicts.append(d["num_conflicting_items"])
                num_conflicting_frs.append(d["num_conflicting_frs"])
                num_decisions.append((d["num_decisions"]))
                satisfied_weighted_fr.append((d["satisfied_weighted_fr"]))
            else:
                num_resource_conflicts.append(0)
                num_conflicting_frs.append(0)
                num_decisions.append(0)
                satisfied_weighted_fr.append(0)


            num_successful_shopping_actions.append((d["num_successful_shopping_actions"]))
            num_incoming_res.append((d["incoming_res"]))

            i += 1

        # plt.plot(ids,resource_conflicts)

        plt1.plot(ids, num_incoming_res, label="num_incoming_res")
        plt1.plot(ids, num_successful_shopping_actions, label="num_successful_shopping_actions")
        plt1.legend()

        plt2.plot(ids, num_decisions, label="num_decisions")
        plt2.plot(ids, num_successful_shopping_actions, label="num_successful_shopping_actions")
        plt2.legend()

        # plt3.plot(ids, shortage, label="Greedy Shortage")
        plt3.plot(ids, num_successful_shopping_actions, label="num_successful_shopping_actions")
        plt3.legend()

        plt4.plot(ids, satisfied_weighted_fr, label="satisfied_weighted_fr")
        plt4.legend()

        plt.show()


