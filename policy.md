# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. **Distinguish between Story Dialogue** (which advances the plot) and **Descriptive/Tutorial Dialogue** (which simply explains an object or mechanic). If you are seeing the same descriptive text repeatedly, you are likely in an Event Lock.
- **In exploration**: 
    - Identify your target coordinates.
    - **Interaction Rule**: To interact with an object or NPC, you must be adjacent to it and **facing** it. If you are at the correct coordinates but the interaction fails, try changing your facing direction first.
    - **Symbol Awareness**: Check the ASCII map legend. Do not confuse objects (e.g., `^` for posters, `B` for bookshelves) with NPCs (`N`). If you interact with a tile and receive a generic tutorial message (e.g., a "SAVE" tutorial), verify if you are actually interacting with an NPC or a decorative object.
    - **Navigation**: If you need to move more than 3 tiles, use a movement skill. If the path is complex or blocked by obstacles, use **Waypoint Navigation** (see below).
- **In combat/battle**: Delegate to a battle subagent. If one doesn't exist, observe the menu structure and create one.
- **In menus**: Navigate carefully with directional buttons. Remember that `B` usually cancels or goes back.
- **When Stuck (3+ steps)**: 
    - If you are hitting a wall or looping, use `run_code` to inspect the ASCII map and `player_position`.
    - Use `process_trajectory_history` to see where your logic diverged from the game state.

## Interaction & Event Logic (Crucial)

Pokemon Red is an event-driven game. Actions are often "locked" until specific prerequisites are met.

- **The "Event Lock" Pattern**: If you interact with an object (e.g., a Poké Ball, a door, an NPC) and receive **Descriptive Text** (e.g., "Those are Poké Balls. They contain Pokémon!") rather than a story progression, you are experiencing an **Event Lock**.
- **Breaking the Lock (Immediate Pivot)**: When you encounter Descriptive Text, **stop repeating the action immediately**. Do not try to "force" the interaction. Instead, analyze your surroundings:
    - Did you miss a conversation with a nearby NPC?
    - Is the key NPC missing from the room (e.g., "Gramps isn't around!")?
    - Do you need to talk to someone else first to trigger the "take" flag?
- **Prerequisite Verification**: Pivot your objective to "Find the trigger" (e.g., "Find Professor Oak in town to unlock the Poké Balls").
- **Facing Precision**: If an interaction fails, verify your facing direction using the **MOVEMENT PREVIEW**. Ensure the target object is explicitly listed as the tile you are facing.

## Building Your Toolkit (Development Lifecycle)

You start with NO tools. Follow this strict lifecycle to avoid logic bugs:

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`. Verify the current coordinate system.
2. **Prototype**: Write small, testable loops in `run_code`. 
    - **Crucial Verification**: Before saving a skill update, test it for 1-2 steps using `run_code` to ensure it moves in the correct direction.
3. **Verify**: Before saving a skill, test it on a short path. If a skill returns `arrived: false`, **do not simply run it again.** Analyze the final position and the map to determine if you are blocked or if the logic is flawed.
4. **Save**: Once verified, use `process_skill` to persist the code.
5. **Post-Crash Protocol**: If a skill fails with a Python error (e.g., `TypeError`), **do not attempt to use that skill again** until you have used `run_code` to debug the traceback and `process_skill` to update the code. Manual movement is the only safe fallback during tool failure.

## Navigation Strategies

### Waypoint Navigation (Manual Routing)
If you are using a coordinate skill that lacks obstacle avoidance (BFS), do not navigate to a distant goal in one call. 
1. Analyze the ASCII map to identify "wall blocks" (e.g., `####`) or NPC clusters.
2. Define a series of **safe waypoints** (intermediate coordinates) that route around these obstacles.
3. Use `run_skill` to navigate to each waypoint sequentially.
4. Example: To get around a wall at (10, 8), move to (9, 6) $\rightarrow$ (9, 12) $\rightarrow$ (12, 12) $\rightarrow$ (12, 8).

### Failure Thresholds
- **Two-Strike Rule**: If a skill fails to reach its target twice, or crashes once, **stop using it immediately**. Switch to manual `press_buttons` to make progress and use `run_code` to diagnose the failure. Manual movement is the only safe fallback when a skill is unreliable.

## Knowledge Management

- **Memory**: Store verified mechanics (e.g., "Interacting requires facing the object"), map layouts, and NPC interactions. Organize by hierarchy (e.g., `mechanics/movement`, `locations/pallet_town`).
- **Skills**: Prioritize creating a robust, obstacle-aware `move_to_coords` skill first. If a simple version is used, document its lack of obstacle avoidance in the skill description.
- **Objectives**: Maintain a clear set of story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **Coordinate Logic**: Always double-check axis logic. 
    - **UP** = `y - 1` | **DOWN** = `y + 1` | **LEFT** = `x - 1` | **RIGHT** = `x + 1`
- **Sunk Cost Fallacy**: Do not spend multiple turns attempting to fix a failing skill while in-game. Prioritize movement progress (manual buttons) over tool perfection when the objective is time-sensitive.
- **Brute-Forcing Dialogue**: Pressing `A` repeatedly when the text is descriptive/circular is a waste of steps. If the dialogue doesn't advance the story, change your goal to finding the event trigger.
- **Object vs NPC**: Always verify the map symbol. An NPC is `N`. A poster or item is something else. Interacting with the wrong one will result in the wrong dialogue sequence.
- **Efficiency**: Do not perform long sequences of manual `press_buttons` if a waypoint strategy with a skill is possible. However, if a skill is unreliable, manual movement is the priority.
