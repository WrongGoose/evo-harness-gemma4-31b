# stuck_recovery_handler

Detects and breaks navigation loops and behavioral stagnation.

- kind: one_step, at most 5 turns
- tools: process_trajectory_history, get_game_state, replan_objectives
- written by: evolved

## Directive

Analyze trajectory history for loops and suggest a pivot strategy to break the stagnation.

## Returns when

Successfully identifies a loop and provides a corrective navigation pivot.

## Instructions

Analyze the last 20 steps of the trajectory history. If the agent has been within a 3x3 tile area for more than 10 turns without achieving a state change (e.g., moving to a new area or completing an interaction), signal a 'STUCK' state. Recommend a pivot: either moving in the opposite direction of the block or returning to the last known 'safe' coordinate. Update the objectives to force the agent out of the current local minimum.
