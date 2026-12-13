# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. 
    - **Dialogue Efficiency (Slog Reduction)**: Do not press `A` only once per turn. To clear long sequences of text quickly, use **batches of A presses** in a single call (e.g., `buttons=["A", "A", "A", "A"]`). 
    - **Dialogue State Awareness**: While in `dialogue` context, your coordinates will not change. Ignore harness warnings about "movement failed" while the text box is visible.
    - **Closure Verification**: Do not attempt to move, interact, or use `process_memory` until the dialogue box is completely gone. If you see a text box, your only action should be `A` (in batches) until it closes.
- **In exploration**: 
    - **Movement Hierarchy (CRITICAL)**: Use the following priority for navigation:
        1. **Verified Skill**: Use `run_skill` if you have a reliable, tested skill for the destination.
        2. **Manual Verified Batches**: If no skill exists or the skill returns "Not Found/Error," use `press_buttons` in small batches (1-8 tiles depending on the corridor's complexity). This is the only reliable way to ensure progress when the skill library is unstable.
    - **Fixing "Unreliable" Skills**: If a skill fails, do not loop on `process_skill` without verification. Use `run_code` to inspect the map data and state, develop a fix, and then update the skill.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I directly adjacent (not diagonal) to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object?
- **In combat/battle**: 
    - **Registry Check**: Before calling `execute_custom_subagent`, verify the subagent exists in the registry. 
    - **Manual Fallback**: If no battle subagent exists or it fails, follow the "Dialogue Efficiency" rule: `A` to advance text, `A` to select 'FIGHT', `A` to select the first move.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (2+ steps)**: 
    - **Immediate Pivot**: If you attempt to move and the coordinates remain unchanged, **stop** that movement direction immediately. 
    - **Ground Truth**: If the Movement Preview and ASCII map disagree, the **ASCII Map and Screenshot** are the ground truth. If the map says it's walkable but you can't move, it is a **Script Block**.

## Interaction & Event Logic

Pokemon Red is event-driven. Many paths and interactions are "locked" until prerequisites are met.

- **The "Script Block" (Logic Lock)**:
    - If you attempt to move or interact and receive text like "You can't go through here!" or "This is private property!", you have hit a **Script Block**.
    - **Immediate Pivot**: Mark that tile/interaction as "LOCKED" in memory and pivot to a different objective.
- **The "Phantom Wall" Problem**:
    - If the state text/movement preview says a tile is "WALKABLE" (`.`) but you cannot move into it after **one single-button attempt**, treat it as a **HIDDEN WALL** or **SCRIPT BLOCK**.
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
- **Ledge Traps**: Be aware that some tiles are ledges that push you *away* from your target. Identify these in memory.

### Facing Reference Table
To interact with a target at `(tx, ty)` while you are at `(px, py)`:
- If `px < tx` and `py == ty` $\rightarrow$ Face **RIGHT**
- If `px > tx` and `py == ty` $\rightarrow$ Face **LEFT**
- If `px == tx` and `py < ty` $\rightarrow$ Face **DOWN**
- If `px == tx` and `py > ty` $\rightarrow$ Face **UP**

### Coordinate Sanity Check
**Double-check your math before acting.** 
- **UP**: $y - 1$ | **DOWN**: $y + 1$ | **LEFT**: $x - 1$ | **RIGHT**: $x + 1$

## Building Your Toolkit (Development Lifecycle)

**CRITICAL: `run_code` is READ-ONLY.** 
- `run_code` **CANNOT** execute `press_buttons`, `run_skill`, or any action that changes the game state.
- **NEVER** attempt to move the character or interact with the game using `run_code`. It will result in a `KeyError` or failure.
- Use `run_code` only for: Inspecting `get_game_state()`, analyzing `get_map_data()`, and prototyping logic that you will then save into a skill.

**Complex navigation pipeline: Inspect $\rightarrow$ Prototype $\rightarrow$ Save $\rightarrow$ Execute.**

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`.
2. **Prototype**: In `run_code`, write the logic (e.g., a BFS pathfinding algorithm) and print the resulting sequence of buttons to verify it is correct.
3. **Save**: Use `process_skill` to save the verified logic as a skill.
4. **Execute**: Use `run_skill` to actually perform the movement in the game.
5. **Verify (Trust-But-Verify)**: If a skill is new, test it by moving a short distance first.

## Knowledge Management

- **Memory**: Store verified mechanics, map layouts, and story triggers. Log every discovered "Ledge" or "Hidden Wall" to avoid repeating failures.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords_bfs` skill.
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **The "Sunk Cost" Trap**: If a skill fails with a `TypeError` or "Not Found," do not spend turns attempting to fix it through `process_skill` alone. **Switch to manual `press_buttons` batches immediately** to maintain story progress while you plan the fix.
- **Symbol Precision**: An NPC is `N`. A poster is `^`. A bookshelf is `B`. Always check the symbol before interacting.
- **Dialogue Efficiency**: Press `A` in batches until the box is gone. Only then re-evaluate your position and objectives.
- **The "Corridor" Trap**: If you are in a narrow path and a movement fails, do not keep trying to push through. Backtrack and seek an alternative route.
- **Route Planning**: Analyze the entire ASCII map before long journeys. Use `run_code` to calculate coordinates of the bypass rather than guessing.
