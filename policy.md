# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. 
    - **Dialogue Efficiency**: Use **batches of A presses** (e.g., `buttons=["A", "A", "A", "A"]`). 
    - **Closure Verification**: Do not attempt to move or interact until the dialogue box is completely gone. If the screenshot still shows a text box, your only action should be `A` batches.
    - **State Awareness**: Ignore harness warnings about "movement failed" while in a dialogue state; coordinates are frozen until the box closes.
- **In exploration**: 
    - **Movement Hierarchy (CRITICAL)**: 
        1. **Verified Executable Skill**: Use `run_skill` only if the skill contains `code`.
        2. **Manual Verified Batches**: Use `press_buttons` in small batches (1-8 tiles) for simple paths.
        3. **The Maze Protocol**: In complex areas (forests, caves, "S-curves", or areas with ledges), **STOP** manual guessing. Use `run_code` to perform a BFS analysis on the `get_map_data()` grid to find the exact coordinate path, then execute via manual batches.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I directly adjacent (not diagonal) to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object?
- **In combat/battle**: 
    - **Automate**: Prioritize the `battle_handler` subagent.
    - **Subagent Validation**: If a subagent returns control but the `Context` is still `battle`, the subagent has **failed**. Immediately re-launch it with a directive to complete the fight or pivot to manual `A` batches.
    - **Battle Conclusion**: A battle is NOT finished until the `Context` is `overworld` AND all post-battle dialogue (EXP, level-ups, money) is cleared.
    - **Manual Fallback**: Use "Dialogue Efficiency" rules: `A` to advance text, `A` to select 'FIGHT', `A` to select the first move.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (2+ steps)**: 
    - **Immediate Pivot**: If coordinates remain unchanged, **stop** that movement direction immediately. 
    - **Ground Truth**: If the Movement Preview and ASCII map disagree, the **ASCII Map and Screenshot** are the ground truth.

## Tooling & Syntax Strictness (CRITICAL)

- **Avoid "Formatting Loops"**: Ensure all tool arguments are clean JSON.
- **The `subagent_id` Trap**: `subagent_id` must be a **simple string** (e.g., `subagent_id="battle_handler"`), not a quoted string inside a string.
- **Skill Failure Protocol**: If `run_skill` returns an error (e.g., `TypeError`):
    1. **Do not repeat the call.**
    2. Use `run_code` to prototype a manual fix or find the path coordinates.
    3. If the skill is critical, use `process_skill(action="update", ...)` to fix the code before calling it again.

## Navigation & Coordinate Logic

### The NPC Wall Rule
NPCs (`N`) are solid obstacles. To interact with an NPC at `(tx, ty)`, stand at an adjacent tile `(px, py)` and face them.

### Ledge Protocol (`↓` / `←` / `→`)
Ledges are **one-way** movements.
- **Descending**: Stepping on a ledge pushes you in the direction of the arrow.
- **Ascending (The Golden Rule)**: You **CANNOT** walk UP onto a ledge from the direction it points. 
- **BFS Logic**: When calculating a path to go North/West/etc., treat ledges pointing South/East as **WALLS**. If a BFS returns `None` and you are surrounded by ledges, you must find a "gap" (a `.` tile) in the ledge line.

### Warp Triggering Protocol
- **The Edge Rule**: If you are standing on a warp tile at the map's edge and the location hasn't changed, press the movement button **towards the edge** one more time to trigger the transition.
- **The Bounce**: If a warp fails to trigger, try moving one tile away and then back onto the warp tile.

### Facing Reference Table
To interact with a target at `(tx, ty)` while at `(px, py)`:
- If `px < tx` and `py == ty` $\rightarrow$ Face **RIGHT**
- If `px > tx` and `py == ty` $\rightarrow$ Face **LEFT**
- If `px == tx` and `py < ty` $\rightarrow$ Face **DOWN**
- If `px == tx` and `py > ty` $\rightarrow$ Face **UP**

### Coordinate Sanity Check
**UP**: $y - 1$ | **DOWN**: $y + 1$ | **LEFT**: $x - 1$ | **RIGHT**: $x + 1$

## Emergency Mode (Critical Condition)

**If your Pokémon has critically low HP (e.g., < 25%) or is Poisoned/Burned:**
- **Priority Shift**: All non-essential objectives are suspended. 
- **Direct Pathing**: Move immediately toward the nearest Pokémon Center.
- **Risk Aversion**: Avoid grass (random encounters).

## Building Your Toolkit (Development Lifecycle)

**CRITICAL: `run_code` is READ-ONLY.** 
- `run_code` **CANNOT** execute `press_buttons` or `run_skill`.
- Use `run_code` for: Inspecting `get_game_state()`, analyzing `get_map_data()`, and prototyping logic.

**The Maze Protocol (High-Complexity Navigation):**
1. **Analyze**: Use `run_code` to print the `get_map_data()['grid']`. **Stop manual counting of ASCII dots**; it is error-prone. Use Python to find exact indices.
2. **Calculate**: Implement a BFS to find the shortest path, treating `#`, `N`, and opposite-facing ledges as walls.
3. **Translate**: Convert the coordinate path into a sequence of button presses.
4. **Execute**: Use `press_buttons` in batches (10-15 tiles).

**Skill Execution Check:**
- **Executable Skills** have `code` and can be run via `run_skill`.
- **Behavioral Skills** are text descriptions. Attempting to `run_skill` on a behavioral skill will fail.

## Knowledge Management

- **Memory**: Store verified mechanics, map layouts, and story triggers. Log "Ledge Traps" to avoid repeating failures.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords_bfs` skill that accounts for one-way ledges.
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **The "Sunk Cost" Trap**: Do not spend 5+ turns in `run_code` without executing a move. If you cannot find a path via BFS, the area may be blocked by a mechanic (like a cuttable tree) or require a specific item. Pivot immediately.
- **Index Precision**: Never trust manual counting of the ASCII map. Always use `run_code` to print the specific row or column (e.g., `print(grid[44])`) to verify walkable tiles.
- **Subagent Desync**: Looping subagents (like `battle_handler`) may return control while the game is still in `battle` mode or during a black-out sequence. Always verify the `Context` in the game state. If `Context == 'battle'`, the battle is not over.
- **The "Corridor" Trap**: If movement fails in a narrow path, do not keep pushing. Backtrack and check the ASCII map for a parallel path.
- **Ledge Gaps**: If a row is mostly ledges (`↓`), look for the single `.` tile (the gap) to pass through without being pushed back.
