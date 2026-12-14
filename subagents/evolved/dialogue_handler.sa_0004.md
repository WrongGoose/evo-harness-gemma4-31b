# dialogue_handler

Automatically advances game dialogue and system messages until the conversation ends or a state change occurs.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear the current dialogue box to resume overworld objectives.

## Returns when

The game state context is no longer 'dialogue' and no dialogue boxes are visible.

## Instructions

Handle all dialogue boxes and NPC interactions. When triggered during a navigation task, the primary goal is to 'clear the noise' and return to overworld movement. Rapidly advance through dialogue using 'A' presses until the dialogue box is gone. If the dialogue requires a choice, prioritize the option that minimizes time spent in the dialogue state.
