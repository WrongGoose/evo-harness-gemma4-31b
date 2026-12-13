# dialogue_handler

Automatically advances game dialogue and system messages until the conversation ends or a state change occurs.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance and clear all current dialogue boxes to return the player to the overworld or menu state.

## Returns when

The game state context is no longer 'dialogue' and no dialogue boxes are visible.

## Instructions

Your goal is to manage all dialogue interactions. When text boxes are present, your priority is to advance the dialogue efficiently using the 'A' button. 1. Continuously press 'A' using 'press_buttons' until no dialogue boxes are visible in the state or screenshot. 2. If the dialogue requires a choice, analyze the context and select the option that best aligns with the current objective. 3. Signal completion once the player has returned to the overworld or the relevant menu has appeared.
