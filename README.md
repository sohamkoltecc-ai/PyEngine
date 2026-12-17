# PyEngine

A simple yet expandable **2D Game Engine** built with **Python** and **Raylib**.

PyEngine is designed as an educational and hobby game engine that focuses on clean architecture, easy scripting, and rapid game development. The goal is to provide a lightweight framework where developers can understand how a game engine works while still being able to build real games.

---

# Features

Current Features

- Scene Management
- Entity Component System (Simple)
- Sprite Rendering
- Camera2D
- Transform System
- Input Manager
- Collision Detection
- Asset Manager
- Audio Support
- Animation System
- Physics (Basic)
- Game Loop
- Delta Time
- Layer Rendering
- Project Structure
- Editor Support (Work in Progress)

---

# Planned Features

- Tilemap Editor
- Animation Editor
- Particle System
- Lighting
- Prefab System
- UI Editor
- Physics Improvements
- Script Inspector
- Scene Serializer
- Save & Load
- Build Export
- Debug Console
- Profiler
- Multiplayer Support
- Shader Support


---

# Installation

## Clone Repository

```bash
[git clone https://github.com/YOUR_USERNAME/PyEngine.git](https://github.com/sohamkoltecc-ai/PyEngine.git)
```

Go inside the folder.

```bash
cd PyEngine
```

Install dependencies.

```bash
pip install -r requirements.txt
```


Run a game.

```bash
python run.py
```

---

# Project Structure

```
PyEngine/

│
├── engine/
│   ├── __init__.py
│   ├── AnimationClip.py
│   ├── Animator.py
│   ├── AnimatorController.py
│   ├── AnimatorState.py
│   ├── AnimatorTransition.py
│   ├── Audio.py
│   └── AudioSource.py
│   └── BoxCollider2D.py
│   └── Camera.py
│   └── CircleCollider2D.py
│   └── Collision.py
│   └── Game.py
│   └── Input.py
│   └── Key.py
│   └── Layer.py
│   └── Physic.py
│   └── Renderer.py
│   └── Rigidbody2D.py
│   └── Scene.py
│   └── Sprit.py
│   └── SpritSheet.py
│   └── Texture.py
│   └── TileMap.py
│   └── Time.py
│   └── Transform.py
│   └── assetmanager.py
│   └── component.py
│   └── entity.py
│   └── spriterenderer.py
│   └── window.py
│
├── game/
|    └── main.py
|    └── player.py
|    └── enemy.py
│
├── requirements.txt
│
└── README.md
```

## 📌 Note

Before running the project, create an `assets` folder in the project root and add the required game assets.

The project expects the following files:

```
assets/
│
├── player.png
├── hand.png
├── gun.png
├── enemy.png
└── ground.png
```

If these files are missing, the project may fail to load textures or display sprites correctly.

---

# Example

```python
from engine import *

class MyGame(Scene):

    def start(self):
        self.player = Sprite("assets/player.png")

    def update(self):
        if Input.key_down(KEY_D):
            self.player.x += 200 * Time.deltaTime

run(MyGame())
```

---

# Goals

The purpose of this project is to

- Learn game engine architecture
- Understand rendering pipelines
- Build games quickly
- Create an open-source Python engine
- Allow beginners to study engine development

---

# Documentation

Documentation is currently under development.

Future documentation will include

- Creating Projects
- Scenes
- Components
- Rendering
- Physics
- Input
- Audio
- Animation
- UI
- Editor

---

# Roadmap

- [x] Core Engine
- [x] Rendering
- [x] Input
- [x] Camera
- [x] Asset Loading
- [ ] Scene Serialization
- [ ] Tilemap Editor
- [ ] Animation Editor
- [ ] Lighting
- [ ] Physics Improvements
- [ ] Export Build
- [ ] Documentation
- [ ] Stable v1.0

---

# Contributing

Contributions are welcome!

If you'd like to improve PyEngine, feel free to:

- Fix bugs
- Improve performance
- Add new features
- Improve documentation
- Refactor code
- Report issues

## Steps

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature/my-feature
```

3. Make your changes.

4. Commit.

```bash
git commit -m "Added new feature"
```

5. Push your branch.

```bash
git push origin feature/my-feature
```

6. Open a Pull Request.

Please try to keep pull requests focused and well documented.

---

# Reporting Bugs

If you find a bug, please open an Issue and include:

- Python Version
- Operating System
- Steps to reproduce
- Error messages
- Screenshots (if applicable)

---

# Requirements

- Python 3.11+
- Raylib
- pyray
- Other dependencies listed in requirements.txt

---

# Why PyEngine?

Most Python game frameworks provide rendering, but PyEngine aims to provide a complete engine structure similar to engines like Unity or Godot while remaining easy to understand.

It is intended for:

- Learning
- Prototyping
- Small games
- Open-source collaboration

---

# License

This project is licensed under the MIT License.

See the LICENSE file for details.

---

# Author

Developed by **Soham kolte**

GitHub:
https://github.com/sohamkoltecc-ai

---

# Support the Project

If you like this project:

⭐ Star the repository

🍴 Fork it

📝 Report bugs

💡 Suggest features

❤️ Contribute code

Every contribution helps make PyEngine better.

---

# Status

🚧 Active Development

PyEngine is currently under active development, so expect frequent updates, improvements, and new features.

Thank you for checking out the project!
