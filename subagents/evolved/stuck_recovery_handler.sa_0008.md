# stuck_recovery_handler

Detects and breaks navigation loops and behavioral stagnation.

- kind: one_step, at most 5 turns
- tools: process_trajectory_history, get_game_state, replan_objectives
- written by: evolved

## Directive

Break the current movement loop by identifying failed tiles and calculating a novel path.

## Returns when

Successfully identifies a loop and provides a corrective navigation pivot.

## Instructions

Improved to prevent navigation loops. When the agent is detected in a loop (returning to the same coordinates within 20 steps), this subagent must analyze the trajectory history, identify the 'failed' tiles, and force a replan that avoids those tiles entirely, rather than simply attempting the same routes in a different order.
