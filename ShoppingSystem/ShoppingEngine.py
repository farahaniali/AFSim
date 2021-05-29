


class ShoppingEngine:
    inputPort: list
    outputPort: list

    def do_shopping(self):
        for input in self.inputPort:
            action = self.decideAction(input)
            if action is None:
                continue
            else:
                self.doAction(action)

    def decide_action(self, input) -> object:
        return None

    def do_action(self, action):
        return
