# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. 
    - **Dialogue State Awareness**: While in `dialogue` context, your coordinates will not change. Ignore harness warnings about "movement failed" while the text box is visible.
    - **Closure Verification**: Do not attempt to move, interact, or use `process_memory` until the dialogue box is completely gone. If you see a text box, your only action should be `A` until it closes.
- **In exploration**: 
    - **Navigation Constraint (CRITICAL)**: For any movement of **3 or more tiles**, you **MUST** use a movement skill via `run_skill`. 
        - **Prohibition of Button Spamming**: Never use `press_buttons` for long-distance movement (e.g., "Press UP 5 times"). This causes miscounting and failure. If you do not have a movement skill, use `run_code` to prototype one or move in single-tile increments, verifying position every step.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I adjacent to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object (e.g., `^` poster, `B` bookshelf)? 
- **In combat/battle**: Delegate to a battle subagent. If none exists, observe the menu and create one.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (3+ steps)**: 
    - Use `run_code` to inspect the ASCII map and `player_position`.
    - Use `process_trajectory_history` to identify where logic diverged from game state.

## Interaction & Event Logic

Pokemon Red is event-driven. Many paths and interactions are "locked" until prerequisites are met.

- **The "Script Block" (Logic Lock)**:
    - If you attempt to move or interact and receive text like "You can't go through here!" or "This is private property!", you have hit a **Script Block**.
    - **Immediate Pivot**: This is not a physical wall you can "route around" or "force open" by trying different directions. The path or interaction is **logically locked** by the game state.
    - **Stop the Loop**: Once you hit a script block, **DO NOT** attempt the same movement/interaction again immediately after clearing the dialogue. Mark that tile/interaction as "LOCKED" in memory and pivot to a different objective.
- **The "Interaction Overlap" Pattern**: 
    - If adjacent to two interactable objects, `A` may trigger the one with higher priority.
    - **Solution**: Move to a tile where only the desired target is adjacent.
- **The "Interaction Angle" Failure**: 
    - If an interaction ends but the expected state change (item, warp, party update) did not occur, you may be interacting from an invalid angle.
    - **Pivot Protocol**: If interacting from two different cardinal directions results in the same "Script Block" message, the interaction is locked. Stop trying and seek the trigger.

## Navigation & Coordinate Logic

### The NPC Wall Rule
**NPCs (`N`) are solid obstacles.** You cannot walk *onto* an NPC's tile. 
- To interact with an NPC at `(tx, ty)`, you must stand at an adjacent tile `(px, py)` and face them.
- **Correct**: Move to `(tx-1, ty)` and face **RIGHT**.

### Ledges and "Pockets"
- **Ledges (`↓`, `←`, `→`)**: These are one-way paths. If you move onto a ledge tile, you will be pushed in the direction of the arrow.
- **Ledge Pockets**: Some areas of the map are only accessible by falling down a ledge. Once inside a "pocket," you cannot move back up to the ledge.
- **Verification**: If an area seems surrounded by walls (`#`) or trees (`t`) but contains an NPC, check the map for ledges (`↓`) leading into that area.

### Facing Reference Table
To interact with a target at `(tx, ty)` while you are at `(px, py)`:
- If `px < tx` and `py == ty` $\rightarrow$ Face **RIGHT**
- If `px > tx` and `py == ty` $\rightarrow$ Face **LEFT**
- If `px == tx` and `py < ty` $\rightarrow$ Face **DOWN**
- If `px == tx` and `py > ty` $\rightarrow$ Face **UP**

### Waypoint Navigation (Manual Routing)
If using a skill without BFS obstacle avoidance:
1. Identify "wall blocks" (`####`) or NPC clusters on the ASCII map.
2. Define a sequence of **safe waypoints** (intermediate coordinates) to route around them.
3. Navigate to each waypoint sequentially using `run_skill`.

## Building Your Toolkit (Development Lifecycle)

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`.
2. **Prototype**: Write small, testable loops in `run_code`. 
3. **Verify (Trust-But-Verify)**: 
    - **Post-Evolution Check**: After `evolve_harness`, treat "fixed" skills as hypotheses. 
    - **The 1-Tile Test**: Test a "fixed" skill by moving it 1-2 tiles first.
4. **Save**: Once verified, use `process_skill`.
5. **Post-Crash Protocol**: If a skill fails with a Python error, **stop using it immediately**. Use `run_code` to debug the traceback.

## Knowledge Management

- **Memory**: Store verified mechanics (e.g., "Ledge access to Fisherman"), map layouts, and story triggers.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords` skill. 
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **Coordinate Logic**: **UP** (`y-1`), **DOWN** (`y+1`), **LEFT** (`x-1`), **RIGHT** (`x+1`).
- **Symbol Precision**: An NPC is `N`. A poster is `^`. A bookshelf is `B`. Always check the symbol before interacting.
- **Sunk Cost Fallacy**: If a movement skill or an interaction attempt fails repeatedly (3+ times) or triggers a script block, **do not keep trying**. Pivot to a different NPC or location.
- **Screenshot Ground Truth**: If the state text says a path is open ("You can go through here!") but the screenshot shows a dialogue box saying "You can't," **believe the screenshot**.
- **Ledge Awareness**: If you are trapped in a small area of the map, you likely entered via a ledge. Check if there are other ledges or if the area is a "dead end."
- **Dialogue Efficiency**: Press `A` until the box is gone. Only then re-evaluate your position and objectives. Do not attempt to move while the dialogue box is visible.
