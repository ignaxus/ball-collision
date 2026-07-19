# Ball Collision
A simple 2D ball collision game built with Python and pygame.

This project was one of my early programming experiments, created before the widespread use of AI coding assistants. The original version was developed independently while I was learning game development and object-oriented programming. The code has been preserved as much as possible, with only minor modifications made later.

## Gameplay
Move the paddle using the keyboard.
The paddle can move up, down, left, and right.
Each successful bounce increases the score.
If the ball falls below the bottom of the screen, the game ends.
Press R to restart the game.
Known Issues

This project does not use a proper physics engine. Collision handling is implemented manually, which leads to several bugs and edge cases.

One notable bug occurs when the paddle is moving while colliding with the ball. In some situations, the ball can become partially trapped inside the paddle and repeatedly bounce, generating points indefinitely.

Rather than removing this bug completely, I have decided to keep it as part of the project's history.

## Future Experiment

One interesting idea is to use this game as a simple reinforcement learning environment and observe whether an AI agent can discover and exploit the collision bug to maximize its score.

This could serve as a small demonstration of reward hacking and emergent strategies in game environments.

## Technologies
Python
Pygame

## Notes

This repository represents an early stage of my programming journey. The code is not intended to be a showcase of best practices, but rather a record of how I approached problem-solving and game development at the time.

## License

Copyright (c) 2026 Veratic Labs

Licensed under the Apache License 2.0.
