# dialogue_handler

Automatically advances game dialogue and system messages until the conversation ends or a state change occurs.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear all active dialogue boxes.

## Returns when

The game state context is no longer 'dialogue' and no dialogue boxes are visible.

## Instructions

Ensure all dialogue boxes are fully cleared by pressing 'A' repeatedly until the game state returns to 'overworld'. Do not return control to the orchestrator until the context is no longer 'dialogue'.
