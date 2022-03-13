import threading

from matplotlib import pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)
import tkinter as tk


class GeneralWidget(threading.Thread):
    def __init__(self):
        super().__init__(daemon=True)
        self.form = tk.Tk()





    def draw(self):
        pass


class ResourceWidget(GeneralWidget):
    def __init__(self):
        super().__init__()
        self.resource_titles = []
        self.resources = []
        self.plot_adaptation()

    def update_resources(self, resources):
        self.resources.append(resources)

    def set_resource_titles(self, resource_titles):
        self.resource_titles = resource_titles

    def start(self) -> None:
        self.form.update()
        self.plot_adaptation()

    def draw(self):
        # prepare data
        data = {
            'Python': 11.27,
            'C': 11.16,
            'Java': 10.46,
            'C++': 7.5,
            'C#': 5.26
        }
        languages = data.keys()
        popularity = data.values()

        figure = Figure(figsize=(6, 4), dpi=100)
        figure_canvas = FigureCanvasTkAgg(figure, self.form)
        # NavigationToolbar2Tk(figure_canvas, self.form)

        axes = figure.add_subplot()

        # create the barchart
        axes.bar(languages, popularity)
        axes.set_title('Top 5 Programming Languages')
        axes.set_ylabel('Popularity')

        figure_canvas.get_tk_widget().pack()

    def plot_adaptation(self):
        figure = Figure(figsize=(6, 4), dpi=100)
        figure_canvas = FigureCanvasTkAgg(figure, self.form)
        plt1 = figure.add_subplot(2, 2, 1)
        plt2 = figure.add_subplot(2, 2, 2)
        plt3 = figure.add_subplot(2, 2, 3)
        plt4 = figure.add_subplot(2, 2, 4)
        i = 0
        ids = []
        num_resource_conflicts = []
        num_conflicting_frs = []
        num_decisions = []
        num_successful_shopping_actions = []
        num_shopping_actions = []
        satisfied_weighted_fr = []
        num_incoming_res = []

        ticks = len(self.resources)
        if ticks >= 1:
            last_num = ticks - 1
            for title in self.resource_titles:
                plt1.bar(title, self.resources[last_num].count(title))

            figure_canvas.get_tk_widget().pack()
        self.form.after(10000, self.plot_adaptation)


class StakeholderWidget(GeneralWidget):
    def __init__(self):
        self.form = tk.Tk()


class FRWidget(GeneralWidget):
    def __init__(self):
        self.form = tk.Tk()
