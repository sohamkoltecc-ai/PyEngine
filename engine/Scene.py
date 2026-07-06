from .entity import Entity
from .Renderer import Renderer
from .Camera import Camera
from .Physics import Physics

class Scene:

    def __init__(self, name="Scene"):

        self.name = name
        self.main_camera = None
        self.entities = []

    def create_entity(self, name):

        entity = Entity(name)
        
        self.entities.append(entity)

        return entity
    
    def create_camera(self, name="Main Camera"):
    
        entity = self.create_entity(name)

        camera = entity.add_component(Camera())

        self.main_camera = camera

        return camera
    
    def set_parent(self, parent, child):
    
        # remove from root list
        if child in self.entities:
            self.entities.remove(child)

        parent.add_child(child)
        
    def render(self):
    
        draw_list = []

        for entity in self.entities:

            self.collect(entity, draw_list)

        draw_list.sort(
            key=lambda e: (
                e.sprite.sorting_layer,
                e.sprite.order
            )
        )

        for entity in draw_list:

            Renderer.draw_entity(entity)
            
    def collect(self, entity, draw_list):
    
        if entity.sprite and entity.sprite.visible:

            draw_list.append(entity)

        for child in entity.children:

            self.collect(child, draw_list)

    def remove_entity(self, entity):

        if entity in self.entities:

            self.entities.remove(entity)

    def find(self, name):

        for entity in self.entities:

            if entity.name == name:

                return entity

        return None
    
    def update(self):
    
        # Update transforms
        for entity in self.entities:
            entity.update_transform()

        # Update entities recursively
        for entity in self.entities:
            self.update_entity(entity)
            
        Physics.update()
            
    def update_entity(self, entity):
        
        entity.update()
        for child in entity.children:
            self.update_entity(child)
            
