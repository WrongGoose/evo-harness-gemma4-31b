# dialogue_resilient_navigator

Navigates to a target coordinate while automatically detecting and clearing any NPC dialogue interruptions encountered along the path.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Clear dialogue and detect if the interaction caused a position reset.

## Returns when

Current coordinates match the target coordinates (X, Y) and context is 'overworld'.

## Instructions

Handle dialogue interactions while monitoring for position resets. After clearing a dialogue box using 'A', immediately compare current coordinates with coordinates prior to the dialogue. If a significant jump (reset) is detected, record the trigger coordinate as a 'danger zone' in memory and signal the orchestrator to avoid that specific coordinate in future navigation plans.
