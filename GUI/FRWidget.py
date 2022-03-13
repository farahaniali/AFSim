import tkinter as tk
import ShoppingSystem.EnvironmentModel


class FRWidget:
    def __init__(self, sim_statistics, environment: ShoppingSystem.EnvironmentModel, master=None):
        # assignment
        self.statistics = sim_statistics
        self.environment = environment

        # build ui
        self.form = tk.Toplevel(master, container='false')
        self.fr_list = tk.Listbox(self.form)
        self.fr_list.configure(height='20', justify='left', selectmode='browse', takefocus=False)
        self.fr_list.place(anchor='nw', x='10', y='30')
        self.label7 = tk.Label(self.form)
        self.label7.configure(cursor='arrow', font='TkDefaultFont', text='Fairness Requirements')
        self.label7.place(anchor='nw', x='10', y='10')
        self.fr_scale = tk.Scale(self.form)
        self.fr_scale.configure(from_='0', label='Importance', orient='horizontal', to='100')
        self.fr_scale.place(anchor='nw', x='150', y='30')
        self.stakeholder_list = tk.Listbox(self.form)
        self.stakeholder_list.configure(height='20', justify='left', selectmode='browse', takefocus=False)
        self.stakeholder_list.place(anchor='nw', x='300', y='30')
        self.label8 = tk.Label(self.form)
        self.label8.configure(cursor='arrow', font='TkDefaultFont', text='Stakeholders')
        self.label8.place(anchor='nw', x='300', y='10')
        self.stakeholder_scale = tk.Scale(self.form)
        self.stakeholder_scale.configure(from_='0', label='Importance', orient='horizontal', to='100')
        self.stakeholder_scale.place(anchor='nw', x='450', y='30')
        self.resource_list = tk.Listbox(self.form)
        self.resource_list.configure(height='20', justify='left', selectmode='browse', takefocus=False)
        self.resource_list.place(anchor='nw', x='600', y='30')
        self.label9 = tk.Label(self.form)
        self.label9.configure(cursor='arrow', font='TkDefaultFont', text='Resources')
        self.label9.place(anchor='nw', x='600', y='10')
        self.resource_scale = tk.Scale(self.form)
        self.resource_scale.configure(from_='0', label='Importance', orient='horizontal', to='100')
        self.resource_scale.place(anchor='nw', x='750', y='30')
        self.lable11 = tk.Label(self.form)
        self.lable11.configure(relief='flat', text='Associate Resources')
        self.lable11.place(anchor='nw', x='10', y='380')
        self.associate_resource = tk.Listbox(self.form)
        self.associate_resource.place(anchor='nw', x='10', y='400')
        self.associate_resources = tk.Listbox(self.form)
        self.associate_resources.place(anchor='nw', x='300', y='400')
        self.label12 = tk.Label(self.form)
        self.label12.configure(cursor='arrow', font='TkTextFont', text='Associated Resources')
        self.label12.place(anchor='nw', x='300', y='380')
        self.fr_add_button = tk.Button(self.form)
        self.fr_add_button.configure(justify='left', text='Add a FR')
        self.fr_add_button.place(anchor='nw', x='150', y='150')
        self.add_stakeholder_button = tk.Button(self.form)
        self.add_stakeholder_button.configure(text='Add Stakeholder')
        self.add_stakeholder_button.place(anchor='nw', x='150', y='450')
        self.button4 = tk.Button(self.form)
        self.button4.configure(text='Add Resource')
        self.button4.place(anchor='nw', x='450', y='450')
        self.update_fr_importance = tk.Button(self.form)
        self.update_fr_importance.configure(cursor='arrow', text='update importance')
        self.update_fr_importance.place(anchor='nw', x='150', y='200')
        self.update_stakehoder_importance = tk.Button(self.form)
        self.update_stakehoder_importance.configure(text='update importance')
        self.update_stakehoder_importance.place(anchor='nw', x='450', y='200')
        self.update_resource_importance = tk.Button(self.form)
        self.update_resource_importance.configure(text='update importance')
        self.update_resource_importance.place(anchor='nw', x='750', y='200')
        self.fr_scrollbar = tk.Scrollbar(self.form)
        self.fr_scrollbar.configure(orient='vertical')
        self.fr_scrollbar.place(anchor='nw', height='320', x='130', y='30')
        self.res_scrollbar = tk.Scrollbar(self.form)
        self.res_scrollbar.configure(orient='vertical')
        self.res_scrollbar.place(anchor='nw', height='320', x='720', y='30')
        self.form.configure(height='600', relief='flat', takefocus=False, width='1000')
        self.form.geometry('320x200')
        self.form.resizable(True, True)

        # scrollbar
        self.fr_list.configure(yscrollcommand=self.fr_scrollbar.set, selectmode="multiple")
        self.fr_scrollbar.configure(command=self.fr_list.yview)
        self.resource_list.configure(yscrollcommand=self.res_scrollbar.set, selectmode="multiple")
        self.res_scrollbar.configure(command=self.resource_list.yview)
        self.stakeholder_list.configure(selectmode="multiple")

        # Main widget
        self.mainwindow = self.form

        # initiate data filling
        self.fill_fields()



    def fill_fields(self):
        resources_titles = self.environment.resource_titles
        i = 1
        for res in resources_titles:
            self.resource_list.insert(i, res)
            i += 1

        frs = self.environment.fr_builder.edges
        i = 1
        for node in frs:
            self.fr_list.insert(i, i)
            i += 1

        stakeholders = self.environment.stakeholder_pool
        i = 1
        for st in stakeholders:
            self.stakeholder_list.insert(i, st)
            i += 1

    def run(self):
        self.mainwindow.mainloop()
