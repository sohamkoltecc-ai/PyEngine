class AnimatorController:
    
    def __init__(self):

        self.states = {}

        self.default_state = None

    def add_state(self, state):

        self.states[state.name] = state

        if self.default_state is None:

            self.default_state = state