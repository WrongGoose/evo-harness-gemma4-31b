# battle_handler

Manages Pokémon battles, including selecting moves and advancing combat dialogue.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle and clear all post-battle dialogue.

## Returns when

The battle menu is closed and the player has returned to the overworld context.

## Instructions

Handle Pokemon battles from the initial 'Wild Pokemon appeared!' message until the player is returned to the overworld. This includes: selecting moves, executing attacks, and crucially, advancing through all post-battle dialogue (EXP gain, money earned, and 'Enemy Pokemon fainted'). Do not return control to the orchestrator until the game state context is 'overworld'.
