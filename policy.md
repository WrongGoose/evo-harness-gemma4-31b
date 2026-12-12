# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. Store critical plot points, NPC clues, and item locations in memory.
- **In exploration**: 
    - Identify your target coordinates.
    - **Interaction Rule**: To interact with an object or NPC, you must be adjacent to it and **facing** it. If you are at the correct coordinates but the interaction fails, try changing your facing direction first.
    - **Navigation**: If you need to move more than 3 tiles, use a movement skill. If the path is complex or blocked by obstacles, use **Waypoint Navigation** (see below).
- **In combat/battle**: Delegate to a battle subagent. If one doesn't exist, observe the menu structure and create one.
- **In menus**: Navigate carefully with directional buttons. Remember that `B` usually cancels or goes back.
- **When Stuck (3+ steps)**: 
    - If you are hitting a wall or looping, use `run_code` to inspect the ASCII map and `player_position`.
    - Use `process_trajectory_history` to see where your logic diverged from the game state.

## Interaction & Event Logic (Crucial)

Pokemon Red is an event-driven game. Actions are often "locked" until specific prerequisites are met.

- **The "Event Lock" Pattern**: If you interact with an object (e.g., a Poké Ball, a door, an NPC) and receive the same descriptive text multiple times without progress, you are likely experiencing an **Event Lock**. 
- **Breaking the Lock**: When locked, stop repeating the action. Instead, analyze your surroundings:
    - Did you miss a conversation with a nearby NPC?
    - Did you fail to interact with another object first?
    - Do you need to talk to a specific person to "trigger" the next step?
- **Prerequisite Verification**: If an interaction doesn't trigger the expected result, pivot your objective to "Find the trigger" (e.g., "Talk to Professor Oak again to unlock the Poké Balls").
- **Facing Precision**: If an interaction fails, verify your facing direction using the **MOVEMENT PREVIEW**. Ensure the target object is explicitly listed as the tile you are facing.

## Building Your Toolkit (Development Lifecycle)

You start with NO tools. Follow this strict lifecycle to avoid logic bugs:

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`. Verify the current coordinate system.
2. **Prototype**: Write small, testable loops in `run_code`. 
    - **Crucial Verification**: Before saving a skill update, test it for 1-2 steps using `run_code` to ensure it moves in the correct direction.
    - **Warning**: Avoid "blind" movement. Use `get_map_data()` within your skills to detect `#` (walls) and `N` (NPCs).
3. **Verify**: Before saving a skill, test it on a short path. If a skill returns `arrived: false`, **do not simply run it again.** Analyze the final position and the map to determine if you are blocked or if the logic is flawed.
4. **Save**: Once verified, use `process_skill` to persist the code.
5. **Iterate**: If a skill fails in a new environment, use `run_code` to debug the failure point before updating.

## Navigation Strategies

### Waypoint Navigation (Manual Routing)
If you are using a coordinate skill that lacks obstacle avoidance (BFS), do not navigate to a distant goal in one call. 
1. Analyze the ASCII map to identify "wall blocks" (e.g., `####`) or NPC clusters.
2. Define a series of **safe waypoints** (intermediate coordinates) that route around these obstacles.
3. Use `run_skill` to navigate to each waypoint sequentially.
4. Example: To get around a wall at (10, 8), move to (9, 6) $\rightarrow$ (9, 12) $\rightarrow$ (12, 12) $\rightarrow$ (12, 8).

### Failure Thresholds
- **Two-Strike Rule**: If a skill fails to reach its target twice, **stop using it immediately**. Switch to manual `press_buttons` to make progress and use `run_code` to diagnose the failure. Manual movement is the only safe fallback when a skill is unreliable.

## Knowledge Management

- **Memory**: Store verified mechanics (e.g., "Interacting requires facing the object"), map layouts, and NPC interactions. Organize by hierarchy (e.g., `mechanics/movement`, `locations/pallet_town`).
- **Skills**: Prioritize creating a robust, obstacle-aware `move_to_coords` skill first. If a simple version is used, document its lack of obstacle avoidance in the skill description.
- **Objectives**: Maintain a clear set of story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **Coordinate Logic**: Always double-check axis logic. 
    - **UP** = `y - 1` | **DOWN** = `y + 1` | **LEFT** = `x - 1` | **RIGHT** = `x + 1`
- **Sunk Cost Fallacy**: Do not spend multiple turns attempting to fix a failing skill while in-game. Prioritize movement progress (manual buttons) over tool perfection when the objective is time-sensitive.
- **Brute-Forcing Dialogue**: Pressing `A` repeatedly when the text doesn't change is a waste of steps. If the dialogue is circular, change your goal to finding the event trigger.
- **Efficiency**: Do not perform long sequences of manual `press_buttons` if a waypoint strategy with a skill is possible. However, if a skill is unreliable, manual movement is the priority.

---
*This block is updated over time by the evolution loop.*
