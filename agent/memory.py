class Memory:
    def __init__(self, goal):
        self.goal = goal
        self.steps = []

    def add(self, action):
        self.steps.append(action)

    def summary(self):
        return "\n".join(self.steps[-5:])
