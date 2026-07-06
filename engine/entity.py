from .spriterenderer import SpriteRenderer
from .Transform import Transform
from .Physics import Physics

class Entity:

    _next_id = 0

    def __init__(self, name):

        self.id = Entity._next_id
        
        Entity._next_id += 1

        self.name = name

        self.active = True

        self.components = []

        # Every Entity always has Transform
        self.transform = Transform()
        
        self.sprite = None

        self.add_component(self.transform)
        
        # hierarchy
        self.parent = None
        self.children = []
        
        self.layer = "Default"

        

    # -------------------------
    # hierarchy functions
    # -------------------------
    def add_child(self, child):
        if child.parent:
            child.parent.remove_child(child)

        child.parent = self
        self.children.append(child)


    def remove_child(self, child):
        if child in self.children:
            self.children.remove(child)
            child.parent = None

    def get_children(self):
        return self.children
    
    
    def add_component(self, component):
    
        component.entity = self

        self.components.append(component)
        
        Physics.register(component)

        if isinstance(component, SpriteRenderer):
            self.sprite = component

        return component

    def get_component(self, component_type):

        for component in self.components:

            if isinstance(component, component_type):

                return component

        return None

    def remove_component(self, component_type):

        for component in self.components:

            if isinstance(component, component_type):

                self.components.remove(component)

                return

    def set_active(self, active):

        self.active = active
        
    def update_transform(self,parent_x=0,parent_y=0,parent_rotation=0,parent_scale_x=1,parent_scale_y=1):

        t = self.transform
    
        t.world_x = parent_x + t.x
        t.world_y = parent_y + t.y
    
        t.world_rotation = parent_rotation + t.rotation
    
        t.world_scale_x = parent_scale_x * t.scale_x
        t.world_scale_y = parent_scale_y * t.scale_y
    
        for child in self.children:
            child.update_transform(
                t.world_x,
                t.world_y,
                t.world_rotation,
                t.world_scale_x,
                t.world_scale_y
            )

    def update(self):
    
        if not self.active:
            return

        for component in self.components:

            if not component.enabled:
                continue

            if not component._started:

                component.start()

                component._started = True

            component.update()