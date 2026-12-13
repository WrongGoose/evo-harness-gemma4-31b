# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. 
    - **Dialogue Efficiency (Slog Reduction)**: To clear long sequences of text, use **batches of A presses** (e.g., `buttons=["A", "A", "A", "A"]`). 
    - **Closure Verification**: Do not attempt to move or interact until the dialogue box is completely gone. If the screenshot still shows a text box, your only action should be `A` batches.
    - **State Awareness**: Ignore harness warnings about "movement failed" while in a dialogue state; coordinates are frozen until the box closes.
- **In exploration**: 
    - **Movement Hierarchy (CRITICAL)**: 
        1. **Verified Skill**: Use `run_skill` if you have a reliable, tested skill for the destination.
        2. **Manual Verified Batches**: Use `press_buttons` in small batches (1-8 tiles) for simple paths.
        3. **The Maze Protocol**: In complex areas (many walls, ledges, or "S-curves"), **STOP** manual guessing. Use `run_code` to perform a BFS analysis on the `get_map_data()` grid to find the exact coordinate path, then execute via manual batches.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I directly adjacent (not diagonal) to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object?
- **In combat/battle**: 
    - **Automate**: Always prioritize the `battle_handler` subagent from the registry.
    - **Manual Fallback**: If the subagent fails or is missing, use the "Dialogue Efficiency" rule: `A` to advance text, `A` to select 'FIGHT', `A` to select the first move.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (2+ steps)**: 
    - **Immediate Pivot**: If coordinates remain unchanged, **stop** that movement direction immediately. 
    - **Ground Truth**: If the Movement Preview and ASCII map disagree, the **ASCII Map and Screenshot** are the ground truth.

## Interaction & Event Logic

- **The "Script Block" (Logic Lock)**: If you receive text like "You can't go through here!", mark that tile/interaction as "LOCKED" in memory and pivot.
- **The "Phantom Wall" Problem**: If a tile is marked walkable (`.`) but you cannot move into it after **one attempt**, treat it as a **HIDDEN WALL** or **SCRIPT BLOCK**.
- **Ledge Logic (`↓`, `←`, `→`)**:
    - **One-Way**: Moving *onto* a ledge tile pushes you in the arrow's direction.
    - **The Ledge Wall**: You cannot move *up* (against the arrow) into a ledge tile. If your path is blocked by a line of `↓`, you must find a gap in the ledge line or find a different route entirely.

## Navigation & Coordinate Logic

### The NPC Wall Rule
**NPCs (`N`) are solid obstacles.** To interact with an NPC at `(tx, ty)`, stand at an adjacent tile `(px, py)` and face them.
- **Correct**: To talk to someone at `(20, 5)`, stand at `(19, 5)` and face **RIGHT**.

### Facing Reference Table
To interact with a target at `(tx, ty)` while at `(px, py)`:
- If `px < tx` and `py == ty` $\rightarrow$ Face **RIGHT**
- If `px > tx` and `py == ty` $\rightarrow$ Face **LEFT**
- If `px == tx` and `py < ty` $\rightarrow$ Face **DOWN**
- If `px == tx` and `py > ty` $\rightarrow$ Face **UP**

### Coordinate Sanity Check
**UP**: $y - 1$ | **DOWN**: $y + 1$ | **LEFT**: $x - 1$ | **RIGHT**: $x + 1$

## Building Your Toolkit (Development Lifecycle)

**CRITICAL: `run_code` is READ-ONLY.** 
- `run_code` **CANNOT** execute `press_buttons` or `run_skill`.
- Use `run_code` for: Inspecting `get_game_state()`, analyzing `get_map_data()`, and prototyping logic.

**The Maze Protocol (High-Complexity Navigation):**
1. **Analyze**: Use `run_code` to print the `get_map_data()['grid']`.
2. **Calculate**: In `run_code`, implement a BFS (Breadth-First Search) to find the shortest path from current `(x, y)` to target `(tx, ty)`, treating `#`, `N`, and opposite-facing ledges as walls.
3. **Translate**: Convert the coordinate path into a sequence of button presses.
4. **Execute**: Use `press_buttons` in batches to follow the calculated path.

**Skill Recovery Protocol:**
- If `run_skill` returns "Skill not found" but the skill is listed in the registry:
    1. Do not loop on the failed call.
    2. Switch to manual batches to maintain progress.
    3. Use `process_skill(action="add", ...)` to re-save the code with the exact ID you are attempting to call.

## Knowledge Management

- **Memory**: Store verified mechanics, map layouts, and story triggers. Log "Ledge Traps" and "Script Blocks" to avoid repeating failures.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords_bfs` skill.
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **The "Sunk Cost" Trap**: If a skill fails with a `TypeError` or "Not Found," do not spend multiple turns attempting to fix it via `process_skill` alone. **Switch to manual `press_buttons` batches immediately** to maintain momentum while you plan the fix.
- **Symbol Precision**: An NPC is `N`. A poster is `^`. A bookshelf is `B`. A door is `D`. Always check the symbol before interacting.
- **Dialogue Efficiency**: Press `A` in batches until the box is gone. Only then re-evaluate position and objectives.
- **The "Corridor" Trap**: If movement fails in a narrow path, do not keep pushing. Backtrack and check the ASCII map for a parallel path or a gap.
- **Battle Management**: When using `battle_handler`, ensure it returns control only when the `Game State` has returned to `overworld` and all victory/experience dialogue is cleared.
