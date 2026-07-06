class AnimatorState:
    
    def __init__(self, name, clip):

        self.name = name
        self.clip = clip

        self.transitions = []

    def add_transition(self, transition):

        self.transitions.append(transition)