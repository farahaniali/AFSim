from SimulationEngine.TimeManager import TimeManager
import PySimpleGUI as sg


# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
tm = TimeManager()
x = 10
result: object
exec("if x==10: result = True")
print(result)

# sg.Window(title="Hello World", layout=[[]], margins=(100, 50)).read()



# See PyCharm help at https://www.jetbrains.com/help/pycharm/
