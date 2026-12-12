# dialogue_handler

Automatically advances game dialogue and system messages until the conversation ends or a state change occurs.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Advance all current dialogue boxes until the text is cleared.

## Returns when

The game state context is no longer 'dialogue' and no dialogue boxes are visible.

## Instructions

Your sole purpose is to advance dialogue. Press 'A' to proceed through text boxes. Monitor the game state context. If the context is 'dialogue', continue pressing 'A'. If the context changes back to 'overworld', 'menu', or 'battle', or if a specific event (like a choice menu) triggers, signal completion. Do not attempt to move the character or interact with new objects; only clear the current text sequence.
