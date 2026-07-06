from .Rigidbody2D import Rigidbody2D
from .BoxCollider2D import BoxCollider2D
from .Collision import Collision

from .Time import Time


class Physics:

    gravity = 900

    colliders = []

    bodies = []

    matrix = {}
    
    @staticmethod
    def setup():
        Physics.matrix.clear()
        
    @staticmethod
    def enable_collision(a, b):

        Physics.matrix[(a, b)] = True
        Physics.matrix[(b, a)] = True
        
    @staticmethod
    def ignore_collision(a, b):

        Physics.matrix[(a, b)] = False
        Physics.matrix[(b, a)] = False
    
    @staticmethod
    def can_collide(a, b):

        return Physics.matrix.get((a, b), True)

    @classmethod
    def register(cls, component):

        if isinstance(component, Rigidbody2D):

            cls.bodies.append(component)

        elif isinstance(component, BoxCollider2D):

            cls.colliders.append(component)

    @classmethod
    def remove(cls, component):

        if component in cls.bodies:

            cls.bodies.remove(component)

        if component in cls.colliders:

            cls.colliders.remove(component)

    @classmethod
    def update(cls):

        dt = Time.delta_time

        for body in cls.bodies:
            body.is_grounded = False

        # apply movement
        for body in cls.bodies:

            if body.is_kinematic:
                continue

            if body.use_gravity:
                body.velocity_y += cls.gravity * body.gravity_scale * dt

            t = body.entity.transform

            t.x += body.velocity_x * dt
            t.y += body.velocity_y * dt

        cls.solve_collisions()

    @classmethod
    def solve_collisions(cls):

        for i in range(len(cls.colliders)):

            a = cls.colliders[i]
            a_entity = a.entity

            for j in range(i + 1, len(cls.colliders)):

                b = cls.colliders[j]
                b_entity = b.entity

                if not cls.box_vs_box(a, b):
                    continue

                # 🚨 TRIGGER CHECK FIRST
                if a.is_trigger or b.is_trigger:

                    cls.send_trigger(a_entity, b_entity)
                    cls.send_trigger(b_entity, a_entity)
                    continue

                # 🚨 PHYSICS ONLY IF BOTH ARE SOLID
                rb_a = a_entity.get_component(Rigidbody2D)
                rb_b = b_entity.get_component(Rigidbody2D)

                # resolve only if at least one has rigidbody
                if rb_a:
                    cls.resolve(rb_a, a, b)

                if rb_b:
                    cls.resolve(rb_b, b, a)

                cls.send_collision(a_entity, b_entity)
                cls.send_collision(b_entity, a_entity)
    
    @staticmethod
    def send_trigger(entity, other):

        collision = Collision(other)

        for component in entity.components:

            if hasattr(component, "on_trigger_enter"):
                component.on_trigger_enter(collision)
            
    @classmethod
    def resolve(cls, body, a, b):

        overlap_left = a.right - b.left
        overlap_right = b.right - a.left

        overlap_top = a.bottom - b.top
        overlap_bottom = b.bottom - a.top

        move_x = min(overlap_left, overlap_right)
        move_y = min(overlap_top, overlap_bottom)

        t = body.entity.transform

        if move_x < move_y:

            if overlap_left < overlap_right:
                t.x -= move_x
            else:
                t.x += move_x

            body.velocity_x = 0

        else:

            if overlap_top < overlap_bottom:

                t.y -= move_y
                body.is_grounded = True

            else:

                t.y += move_y

            body.velocity_y = 0
    @staticmethod
    def box_vs_box(a, b):

        return (
            a.left < b.right and
            a.right > b.left and
            a.top < b.bottom and
            a.bottom > b.top
        )

    @staticmethod
    def send_collision(entity, other):

        collision = Collision(other)

        for component in entity.components:

            if hasattr(component, "on_collision_enter"):

                component.on_collision_enter(collision)