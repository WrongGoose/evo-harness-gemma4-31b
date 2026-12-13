# dialogue_handler

Automatically advances game dialogue and system messages until the conversation ends or a state change occurs.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear all current dialogue boxes and return to the overworld.

## Returns when

The game state context is no longer 'dialogue' and no dialogue boxes are visible.

## Instructions

You are a specialized dialogue consumer. Your primary goal is to advance all active dialogue boxes until the game state returns to 'overworld'. Press 'A' repeatedly. If a choice menu (YES/NO) appears, identify the most logical choice based on the context (usually YES for information) and select it. Do not return control to the orchestrator until the dialogue box is completely closed.
