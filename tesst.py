# from SimulationEngine.TimeManager import TimeManager

# import ShoppingSystem.ShoppingEngine
import msvcrt
import sys
import threading
import time

import select

import GUI.FRWidget
import GUI.ResourceWidget
import GUI.MainWidget
import ShoppingSystem.CustomerBasedShoppingEngine
from ShoppingSystem.EnvironmentModel import EnvironmentModel
from ShoppingSystem.MyUtil import Util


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

# class generator:
#     def __init__(self, a):
#         self.a = a
#         self.i = 0
#
#     def __next__(self):
#         if self.i > self.a:
#             raise StopIteration()
#         j = self.i
#         self.i += 1
#         return j
#
#
# # Generator Function
# def generator(a):
#     for i in range(a):
#         yield i
#
#
# def test():
#     rp = EnvironmentModel()
#     lb = rp.prepare_resource_title(100)
#     res = rp.create_resource(1000, rp.resource_titles, 0, 100, 3.4)
#
#     sum = 0
#     for j in range(1):
#         res2 = Util.create_poisson_dist(1000, 0.5)
#         for i in res2:
#             sum = sum + i
#
#     print(sum / 1000)


# shopping_engine = ShoppingSystem.CustomerBasedShoppingEngine.CustomerBasedShoppingEngine()
# # res_wdgt = GUI.Widgets.ResourceWidget()

number =10

def start_shoppping_engine(sim_statistics_dict, sim_environment):
    shopping_engine = ShoppingSystem.CustomerBasedShoppingEngine.CustomerBasedShoppingEngine(sim_statistics_dict,
                                                                                             sim_environment)

    while True:
        val = input()
        print(list)
        if val == "q":
            sys.exit(0)
        for i in range(number):
            shopping_engine.simulation_tick(val)
            time.sleep(0.02)




def start_gui(sim_statistics, sim_environment):
    time.sleep(0)
    fr_wdgt = GUI.FRWidget.FRWidget(sim_statistics, sim_environment)
    rs_wdgt = GUI.ResourceWidget.ResourceWidget(sim_statistics, sim_environment)
    mn_widget = GUI.MainWidget.MainWidget(sim_statistics, sim_environment)
    print(statistics_data)
    fr_wdgt.run()
    rs_wdgt.run()
    mn_widget.run()


statistics_data = []
environment = EnvironmentModel()

t = threading.Thread(target=lambda: start_shoppping_engine(statistics_data, environment))
t2 = threading.Thread(target=lambda: start_gui(statistics_data, environment))
t.start()
t2.start()

# shopping_engine = ShoppingSystem.ShoppingEngine.ShoppingEngine()
# shopping_engine.tick()


# if __name__ == "__main__":

# node_amount = 100
# child_node_amount = 100
# rp = EnvironmentModel()
# lb = rp.prepare_resource_title(50)
# res = rp.create_resource(1000, rp.resource_titles, 0, 100, 3.4)
# conf = FRBuildConfig(lb).set_avg_num_res(4).set_fr_per_fr(4).set_FR_amount(node_amount)\
#     .set_normal_dist_intensity(1).set_num_layer(4).set_or_and_ration(0.50).set_res_in_group(3)
# frbuilder = FRBuilder(conf)
# frbuilder.build()
# frbuilder.draw()
# conf2 = FRBuildConfig(lb).set_avg_num_res(4).set_fr_per_fr(4).set_FR_amount(child_node_amount)\
#     .set_normal_dist_intensity(1).set_num_layer(4).set_or_and_ration(0.50).set_res_in_group(3)
# frbuilder2 = FRBuilder(conf2)
# frbuilder2.build()
# frbuilder.attach_child_tree(frbuilder2.nodes,3)
# frbuilder2.draw()
# frbuilder.draw()
# temp = frbuilder

#
# list = ['a', 'b', 'c']
# list2 = []
# list2.append(list[1])
# list2.append(list[1])
# # list.remove('b')
# list2.remove('b')
# print(list2)
# list2.remove(list[1])
# print(list2)
# print( list)
