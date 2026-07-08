from engine import Game, Scene, Renderer, SpriteRenderer, Time, Input, Key, SpriteSheet, Animator, AnimationClip, AnimatorController, AnimatorState, AnimatorTransition, Rigidbody2D, BoxCollider2D, TileMap, AudioSource
from game.player import Player
from game.enemy import Enemy
import os
game = Game(
    "My Engine",
    1280,
    720
)

scene = Scene("Main")

game.load_scene(scene)
print(game.scene)
print(scene)
print(game.scene is scene)

camera = scene.create_camera()


@game.start
def start():
    
    print("Game Started")
    gun = scene.create_entity("Gun")
    player = scene.create_entity("Player")
    enemy = scene.create_entity("Enemy")
    hand = scene.create_entity("Enemy")
    
    tilemap = TileMap(scene, 32)

    # ground
    # for x in range(0, 20):
    #     tilemap.set(x, 10, "assets/gun.png", solid=True)

    # # floating platform
    # for x in range(5, 10):
    #     tilemap.set(x, 7, "assets/gun.png", solid=True)
    
    # player.add_component(
    #     SpriteRenderer("assets/Chicken.png")
    # )

    sheet = SpriteSheet(
        "assets/Chicken.png",
        32,
        32
    )

    player.add_component(
        SpriteRenderer(
            sheet
        )
    )
    
    player.add_component(
        AudioSource(
            "assets/jump.wav"
        )
    )
    
    player.add_component(
        Rigidbody2D()
    )

    player.add_component(
        BoxCollider2D(32, 32)
    )
    
    animator = player.add_component(
        Animator()  
    )

    walk = AnimationClip("Walk", fps=8, loop=True)
    walk.add_frame(1)
    walk.add_frame(3)
    # walk.add_frame(6)
    # walk.add_frame(7)

    idle = AnimationClip("Idle", fps=8, loop = True)
    idle.add_frame(0)
    idle.add_frame(2)
    # idle.add_frame(2)
    # idle.add_frame(3)
    
    animator.add_clip(walk)
    animator.add_clip(idle)
    

    idle_state = AnimatorState("Idle", idle)

    run_state = AnimatorState("Walk", walk)
    
    idle_state.add_transition(
        AnimatorTransition(
            "Walk",
            lambda: Input.key_down(Key.D)
        )
    )

    run_state.add_transition(
        AnimatorTransition(
            "Idle",
            lambda: not Input.key_down(Key.D)
        )
    )

    controller = AnimatorController()

    controller.add_state(idle_state)

    controller.add_state(run_state)
    
    animator.set_controller(controller)
    
    animator.play("Idle")
    
    player.sprite.frame = 0
    
    player.transform.x = 300
    player.transform.y = 200
    player.transform.scale_x = 10
    player.transform.scale_y = 10
    

    
    camera.follow(player)

    camera.offset_x = 640
    camera.offset_y = 360

    camera.zoom = 1.0

    camera.smooth = 8
    
    gun.add_component(
        SpriteRenderer("assets/gun.png")
    )
    

    
    enemy.add_component(
        SpriteRenderer("assets/enemy.png")
    )
    
    hand.add_component(
        SpriteRenderer("assets/enemy.png")
    )
    
    enemy.add_component(
        Enemy()
    )
    
    enemy.add_component(
        BoxCollider2D(1200, 1200)
    )
    
    enemy.transform.x = 300
    enemy.transform.y = 400
    enemy.transform.scale_x = 10
    enemy.transform.scale_y = 10
    
    
    gun.transform.x = 500
    gun.transform.y = 300
    
    gun.add_component(
        BoxCollider2D(3000, 4000, True)
    )
    
    player.add_component(
        Player()
    )
    
    hand.transform.x = 100
    hand.transform.y = 100

    scene.set_parent(player, hand)
    # scene.set_parent(enemy, gun)
    
    

@game.update
def update():
    pass


@game.draw
def draw():
    Renderer.text( f"FPS : {Time.fps}", 10, 20, 40)


