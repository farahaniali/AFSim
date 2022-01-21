# from SimulationEngine.TimeManager import TimeManager
from char import char
from ShoppingSystem.EnvironmentModel import EnvironmentModel
from ShoppingSystem.MyUtil import Util as util
from numpy.random import default_rng
from ShoppingSystem.MyUtil import Util as util
from ShoppingSystem.MyUtil import CSVWriter


from ShoppingSystem.MyUtil import LabelGen as lg
import numpy as np
import matplotlib.pyplot as plt
import PySimpleGUI as sg


# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

#
# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
#
#
# # Press the green button in the gutter to run the script.
# tm = TimeManager()
# x = 10
# result: object
# exec("if x==10: result = True")
# print(result)


def test():
    rp = EnvironmentModel()
    lb = rp.prepare_resource_title(100)
    res = rp.create_resource(1000, rp.resource_titles, 0, 100, 3.4)

    sum = 0
    for j in range(1000):
        res2 = util.create_poisson_dist(1, 0.5)
        for i in res2:
            sum = sum + i

    print(sum / 1000)


# if __name__ == "__main__":
#     test()


li = ["1","2","3"]
li.remove("1")
print (li)
lis.re




# res.sort()
# print(res2)


#
# def create_normal_stakeholder(mu, sig, num):
#     data = np.random.normal(mu,sig,num)
#     return data
#
#
# lable = lg.create_list(100)
#
#
# li = create_normal_stakeholder(100, 100, 1000)
# # plt.hist(li,bins=50)
# # plt.xlim(0,200)
# #
# # plt.show()
#
# print (li)
# sum = 0
# for i in li:
#     sum = sum + float(i)
#
# print (sum)
#
# print(lable)
# # sg.Window(title="Hello World", layout=[[]], margins=(100, 50)).read()
#


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
