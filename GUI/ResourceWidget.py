import tkinter as tk
import random

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg)
import ShoppingSystem.EnvironmentModel

class ResourceWidget:
    def __init__(self, sim_statistics, environment: ShoppingSystem.EnvironmentModel,master=None):
        self.resource_titles = []
        self.resources = []

        # assignment
        self.statistics = sim_statistics
        self.environment = environment

        # build ui
        self.form = tk.Tk() if master is None else tk.Toplevel(master)
        self.resource_list = tk.Listbox(self.form)
        self.resource_list.configure(selectmode='multiple')
        self.resource_list.place(anchor='nw', x='10', y='20')
        self.label1 = tk.Label(self.form)
        self.label1.configure(text='ResourceTypes')
        self.label1.place(anchor='nw', x='10', y='0')
        self.resource_canvas = tk.Canvas(self.form)
        self.resource_canvas.configure(background='#6e6e6e', confine='false', height='200', width='300')
        self.resource_canvas.place(anchor='nw', x='200', y='20')
        self.label3 = tk.Label(self.form)
        self.label3.configure(font='TkDefaultFont', text='Resources Plot')
        self.label3.place(anchor='nw', x='200', y='0')
        self.form.configure(height='300', width='600')

        # Main widget
        self.mainwindow = self.form

        # fill data
        self.fill_data()


        self.draw()

    def fill_data(self):
        resources_titles = self.environment.resource_titles
        i = 1
        for res in resources_titles:
            self.resource_list.insert(i, res)
            i += 1

    def draw(self):

        self.figure = Figure(figsize=(6, 4), dpi=100)
        self.figure2 = Figure(figsize=(6, 5), dpi=100)
        self.resource_canvas = FigureCanvasTkAgg(self.figure, self.form)
        self.incoming_resource_canvas = FigureCanvasTkAgg(self.figure2, self.form)
        # NavigationToolbar2Tk(figure_canvas, self.form)
        self.axes = self.figure.add_subplot()
        self.income_plot = self.figure2.add_subplot()
        # self.outgoing_plot = self.figure2.add_subplot()

        # create the barchart

        self.resource_canvas.get_tk_widget().place(anchor='nw', x='200', y='20')
        self.incoming_resource_canvas.get_tk_widget().place(anchor='nw', x='900', y='20')


        # self.axes.set_title('Resources')
        # self.axes.set_ylabel('Available Stock')

        self.update()


    def draw_resource_income(self):
        i = 0
        ids = []
        num_resource_conflicts = []
        num_conflicting_frs = []
        num_decisions = []
        num_successful_shopping_actions = []
        num_shopping_actions = []
        satisfied_weighted_fr=[]
        num_incoming_res = []
        if len(self.statistics) > 0: pass
        else:
            return

        for d in self.statistics:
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
        data_len = len(num_incoming_res)
        if data_len > 50:
            num_incoming_res = num_incoming_res [data_len-50:data_len-1]
            num_successful_shopping_actions = num_successful_shopping_actions [data_len-50:data_len-1]
            ids = ids [data_len-50:data_len-1]
        self.income_plot.plot(ids, num_incoming_res, label="num_incoming_res")
        self.income_plot.plot(ids, num_successful_shopping_actions, label="num_successful_shopping_actions")
        self.income_plot.legend()
        self.incoming_resource_canvas.draw_idle()



    def update(self):
        resource_titles = self.environment.resource_titles
        resources = self.environment.resource_pool
        for title in resource_titles:
            self.axes.bar(title, resources.count(title))

        # temp
        self.draw_resource_income()


        self.resource_canvas.draw_idle()

        # statistics.
        self.form.update()
        self.form.after(50,func=self.draw)

    def plot(self):
        pass

    def run(self):
        self.mainwindow.mainloop()

