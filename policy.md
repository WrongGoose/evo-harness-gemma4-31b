# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. 
    - **Dialogue State Awareness**: While in `dialogue` context, your coordinates will not change. Ignore harness warnings about "movement failed" while the text box is visible.
    - **Closure Verification**: Do not attempt to move, interact, or use `process_memory` until the dialogue box is completely gone. If you see a text box, your only action should be `A` until it closes.
- **In exploration**: 
    - **Movement Efficiency (CRITICAL)**: For any movement of **3 or more tiles**, you **MUST** use a movement skill via `run_skill`. 
        - **ABSOLUTE PROHIBITION on "Verified Batches"**: Do not move in "small, verified batches" (e.g., "Press LEFT twice") to reach a distant goal. This is an inefficient waste of steps.
        - **Fixing "Unreliable" Skills**: If a skill fails, do not revert to manual button pressing. Instead, use `run_code` to prototype a fix, verify it, and update the skill via `process_skill`. The goal is a robust, autonomous navigator, not manual micro-management.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I directly adjacent (not diagonal) to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object?
- **In combat/battle**: Delegate to a battle subagent. If none exists, observe the menu and create one.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (2+ steps)**: 
    - **Immediate Pivot**: If you attempt to move and the coordinates remain unchanged, **stop** that movement direction immediately. Do not try a second time.
    - Use `run_code` to inspect the ASCII map and `player_position`.
    - Use `process_trajectory_history` to identify where logic diverged from game state.

## Interaction & Event Logic

Pokemon Red is event-driven. Many paths and interactions are "locked" until prerequisites are met.

- **The "Script Block" (Logic Lock)**:
    - If you attempt to move or interact and receive text like "You can't go through here!" or "This is private property!", you have hit a **Script Block**.
    - **Immediate Pivot**: This is not a physical wall. The path is logically locked. Mark that tile/interaction as "LOCKED" in memory and pivot to a different objective.
- **The "Phantom Wall" Problem**:
    - If the state text/movement preview says a tile is "WALKABLE" (`.`) but you cannot move into it after **one single-button attempt**, treat it as a **HIDDEN WALL** or **SCRIPT BLOCK**.
    - **Verification**: Before marking it as a permanent wall in memory, check the screenshot. If the screenshot shows a tree, hedge, or NPC that the ASCII map missed, the screenshot is the Ground Truth.
- **The "Interaction Overlap" Pattern**: 
    - If adjacent to two interactable objects, `A` may trigger the one with higher priority.
    - **Solution**: Move to a tile where only the desired target is adjacent.

## Navigation & Coordinate Logic

### The NPC Wall Rule
**NPCs (`N`) are solid obstacles.** You cannot walk *onto* an NPC's tile. 
- To interact with an NPC at `(tx, ty)`, you must stand at an adjacent tile `(px, py)` and face them.
- **Correct**: Move to `(tx-1, ty)` and face **RIGHT**.

### Ledges and "Pockets"
- **Ledges (`↓`, `←`, `→`)**: These are one-way paths. If you move onto a ledge tile, you will be pushed in the direction of the arrow.
- **Ledge Traps**: Be aware that some tiles are ledges that push you *away* from your target. If you attempt to move to a tile and are pushed back to your previous position, identify it as a ledge in memory.

### Facing Reference Table
To interact with a target at `(tx, ty)` while you are at `(px, py)`:
- If `px < tx` and `py == ty` $\rightarrow$ Face **RIGHT**
- If `px > tx` and `py == ty` $\rightarrow$ Face **LEFT**
- If `px == tx` and `py < ty` $\rightarrow$ Face **DOWN**
- If `px == tx` and `py > ty` $\rightarrow$ Face **UP**

### Coordinate Sanity Check
**Double-check your math before acting.** 
- **UP**: $y - 1$
- **DOWN**: $y + 1$
- **LEFT**: $x - 1$
- **RIGHT**: $x + 1$

## Building Your Toolkit (Development Lifecycle)

**Complex navigation should follow this pipeline: BFS $\rightarrow$ Prototype $\rightarrow$ Skill.**

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`.
2. **BFS Pathfinding**: When navigating a complex area (like a city), use `run_code` to implement a BFS (Breadth-First Search) algorithm to find the shortest path. 
    - **Crucial**: This is the only way to avoid "back-and-forth" loops. 
    - **Adaptive BFS**: If a BFS path fails in-game (hitting a hidden wall), use `run_code` again to re-run the BFS, marking the failed tile as a wall in the grid.
3. **Prototype**: Write small, testable loops in `run_code`. 
4. **Verify (Trust-But-Verify)**: 
    - **The 1-Tile Test**: Test a "fixed" skill by moving it 1-2 tiles first.
5. **Save**: Once verified, use `process_skill`. **Do not be afraid to update skills multiple times to achieve perfect reliability.**

## Knowledge Management

- **Memory**: Store verified mechanics, map layouts, and story triggers. Log every discovered "Ledge" or "Hidden Wall" to avoid repeating failures.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords` skill based on BFS.
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **The "Sunk Cost" Trap**: If a movement fails, do not "try again" to see if it was a fluke. If coordinates didn't change, the path is blocked. Pivot immediately.
- **Symbol Precision**: An NPC is `N`. A poster is `^`. A bookshelf is `B`. Always check the symbol before interacting.
- **Dialogue Efficiency**: Press `A` until the box is gone. Only then re-evaluate your position and objectives.
- **The "Corridor" Trap**: If you are in a narrow path and a movement fails, do not keep trying to push through. Backtrack to the last known open area and seek an alternative route.
- **Route Planning**: Before executing a long journey, analyze the entire ASCII map. Use your memory of "LOCKED" tiles to exclude paths from your plan. Do not guess the path; use `run_code` to calculate the exact coordinates of the bypass.
