# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. Store critical plot points, NPC clues, and item locations in memory.
- **In exploration**: 
    - Identify your target coordinates.
    - **Interaction Rule**: To interact with an object or NPC, you must be adjacent to it and **facing** it. If you are at the correct coordinates but the interaction fails, try changing your facing direction first.
    - If you need to move more than 3 tiles, use a movement skill.
- **In combat/battle**: Delegate to a battle subagent. If one doesn't exist, observe the menu structure and create one.
- **In menus**: Navigate carefully with directional buttons. Remember that `B` usually cancels or goes back.
- **When Stuck (3+ steps)**: 
    - If you are hitting a wall or looping, use `run_code` to inspect the ASCII map and `player_position`.
    - Use `process_trajectory_history` to see where your logic diverged from the game state.

## Building Your Toolkit (Development Lifecycle)

You start with NO tools. Follow this strict lifecycle to avoid logic bugs (like inverted axes) and inefficient movement:

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`. Verify the current coordinate system (e.g., does Y increase as you move DOWN?).
2. **Prototype**: Write small, testable loops in `run_code`. 
    - **Warning**: Avoid "blind" movement (pressing a button without checking the map). 
    - **Best Practice**: Use `get_map_data()` within your skills to detect `#` (walls) and `N` (NPCs) and route around them.
3. **Verify**: Before saving a skill, test it on a short path. If a skill returns `arrived: false`, **do not simply run it again.** Analyze the final position and the map to determine if you are blocked by an obstacle.
4. **Save**: Once verified, use `process_skill` to persist the code.
5. **Iterate**: If a skill fails in a new environment, use `run_code` to debug the specific failure point before updating the skill.

## Knowledge Management

- **Memory**: Store verified mechanics (e.g., "Interacting requires facing the object"), map layouts, and NPC interactions. Organize by hierarchy (e.g., `mechanics/movement`, `locations/pallet_town`).
- **Skills**: Prioritize creating a robust, obstacle-aware `move_to_coords` skill first.
- **Objectives**: Maintain a clear set of story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **Coordinate Logic**: Always double-check axis logic. In the Game Boy coordinate system, **UP is (y-1)** and **DOWN is (y+1)**.
- **Skill Failure Analysis**: If `run_skill` fails to reach a target after max moves, it is likely due to a wall or a logic error. Check the ASCII map to see if the path is clear.
- **Efficiency**: Do not perform long sequences of manual `press_buttons` for movement. This is slow and prone to error. Prototype a skill instead.

---
*This block is updated over time by the evolution loop.*
