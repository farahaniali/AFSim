import string
from enum import Enum


class ActionType(Enum):
    AddUser = 1
    DeleteUser = 2
    AddItemToUsersBasket = 3
    RemoveItemFromUsersBasket = 4
    ChangeResourceTuple = 5


class Action:
    type: ActionType
    action_string: string
    #
    # def run_action(self):
    #     return exec(self.action_string)
