import tkinter as tk
from tkinter import NW

import ShoppingSystem.EnvironmentModel
from PIL import Image, ImageSequence, ImageTk


class MainWidget:
    def __init__(self, sim_statistics, environment: ShoppingSystem.EnvironmentModel, master=None):
        # assignment
        self.statistics = sim_statistics
        self.environment = environment

        # build ui
        self.form = tk.Toplevel(master, container='false')
        self.sim_status = tk.Label(self.form)
        self.sim_status.configure(font='TkDefaultFont', text='Simulation is Running')
        self.sim_status.place(anchor='nw', x='50', y='30')
        self.anime_canvas = tk.Canvas(self.form)
        self.anime_canvas.configure(background='#6e6e6e', height='600', width='800')
        self.anime_canvas.place(anchor='nw', x='50', y='50')
        self.resume_pause_button = tk.Button(self.form)
        self.resume_pause_button.configure(justify='left', text='Resume')
        self.resume_pause_button.place(anchor='nw', x='300', y='200')
        self.continues_radio_button = tk.Radiobutton(self.form)
        self.continues_radio_button.configure(justify='left', offrelief='flat', text='continues simulation')
        self.continues_radio_button.place(anchor='nw', x='380', y='100')
        self.discrete_radio_button = tk.Radiobutton(self.form)
        self.discrete_radio_button.configure(justify='center', offrelief='flat', text='discerete simulation')
        self.discrete_radio_button.place(anchor='nw', x='380', y='130')
        self.clock_tick_button = tk.Button(self.form)
        self.clock_tick_button.configure(font='TkDefaultFont', takefocus=False, text='tick!')
        self.clock_tick_button.place(anchor='nw', x='380', y='250')
        self.simulation_speed_scale = tk.Scale(self.form)
        self.simulation_speed_scale.configure(from_='0', label='Speed', orient='horizontal', takefocus=False)
        self.simulation_speed_scale.configure(to='100')
        self.simulation_speed_scale.place(anchor='nw', x='380', y='170')
        self.form.configure(height='350', relief='flat', takefocus=True, width='800')
        self.form.geometry('320x200')

        self.load_image()
        self.update_animaiton()


    def run(self):
        self.form.mainloop()

    def update_animaiton(self):
        current_time = len(self.statistics)
        self.anime_canvas.create_image(120, 90 , image=self.images[current_time % len(self.images)])
        self.form.update()
        self.form.after(50,func=self.update_animaiton)

    def load_image(self):
        im = Image.open("res/3.gif")
        self.images = []
        # To iterate through the entire gif
        for frame in ImageSequence.Iterator(im):
            image = ImageTk.PhotoImage(frame)
            self.images.append(image)
