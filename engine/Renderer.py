import pyray as rl

_current_camera = None
class Renderer:

    @staticmethod
    def set_camera(camera):
        Renderer._current_camera = camera
        
    @staticmethod
    def begin_world():

        if Renderer._current_camera:

            rl.begin_mode_2d(
                Renderer._current_camera.camera
            )
    
    @staticmethod
    def end_world():

        if Renderer._current_camera:
            rl.end_mode_2d()
    
    @staticmethod
    def begin():

        rl.begin_drawing()
        rl.clear_background(rl.RAYWHITE)
        

    @staticmethod
    def end():

        rl.end_drawing()

    @staticmethod
    def text(text, x, y, size=20):

        rl.draw_text(text, x, y, size, rl.BLACK)
        
    @staticmethod
    def sprite(sprite, transform):

        if not sprite.visible:
            return

        texture = sprite.texture

        width = texture.width
        height = texture.height

        src_width = width
        src_height = height

        if sprite.flip_x:
            src_width *= -1

        if sprite.flip_y:
            src_height *= -1

        if sprite.sheet:
    
            x, y, w, h = sprite.sheet.get_frame(
            sprite.frame
            )

        else:

            x = 0
            y = 0
            w = texture.width
            h = texture.height


        source = rl.Rectangle(
        x,
        y,
        w if not sprite.flip_x else -w,
        h if not sprite.flip_y else -h
        )

        destination = rl.Rectangle(
            transform.world_x,
            transform.world_y,
            abs(w) * transform.world_scale_x,
            abs(h) * transform.world_scale_y
        )

        origin = rl.Vector2(
            destination.width * sprite.pivot_x,
            destination.height * sprite.pivot_y
        )

        if isinstance(sprite.color, tuple):
    
            r, g, b = sprite.color[:3]
            
            color = rl.Color(r, g, b, sprite.alpha)

        else:

            r = sprite.color.r
            g = sprite.color.g
            b = sprite.color.b

            color = rl.Color(
                r,
                g,
                b,
                sprite.alpha
            )

        rl.draw_texture_pro(
            texture.texture,
            source,
            destination,
            origin,
            transform.world_rotation,
            color
        )
        
    @staticmethod
    def draw_entity(entity):

        if not entity.active:
            return

        if entity.sprite:

            Renderer.sprite(
                entity.sprite,
                entity.transform
            )

        for child in entity.children:

            Renderer.draw_entity(child)