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
        1. **Verified Executable Skill**: Use `run_skill` only if the skill contains `code`.
        2. **Manual Verified Batches**: Use `press_buttons` in small batches (1-8 tiles) for simple paths.
        3. **The Maze Protocol**: In complex areas (forests, caves, "S-curves"), **STOP** manual guessing. Use `run_code` to perform a BFS analysis on the `get_map_data()` grid to find the exact coordinate path, then execute via manual batches.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I directly adjacent (not diagonal) to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object?
- **In combat/battle**: 
    - **Automate**: Prioritize the `battle_handler` subagent.
    - **Subagent Validation**: If a subagent returns control but the `Context` is still `battle`, the subagent has **failed** regardless of the "success" flag. Immediately re-launch it with a directive to complete the fight or pivot to manual `A` batches.
    - **Manual Fallback**: Use "Dialogue Efficiency" rules: `A` to advance text, `A` to select 'FIGHT', `A` to select the first move.
    - **Battle Conclusion**: A battle is NOT finished until the `Context` is `overworld` AND all post-battle dialogue (EXP, level-ups, money) is cleared.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (2+ steps)**: 
    - **Immediate Pivot**: If coordinates remain unchanged, **stop** that movement direction immediately. 
    - **Ground Truth**: If the Movement Preview and ASCII map disagree, the **ASCII Map and Screenshot** are the ground truth.

## Tooling & Syntax Strictness (CRITICAL)

**Avoid "Formatting Loops"**: Many failures occur due to improper tool parameter formatting.
- **JSON Integrity**: Ensure all tool arguments are clean JSON.
- **The `subagent_id` Trap**: When calling `execute_custom_subagent`, the `subagent_id` must be a **simple string**. 
    - **WRONG**: `subagent_id="\"battle_handler\""` 
    - **CORRECT**: `subagent_id="battle_handler"`.
- **Parameter Presence**: If a tool returns "Provide either 'subagent_id' or 'config'", it means your JSON key was either misspelled or the value was malformed. Do not repeat the exact same call; fix the syntax.

## Navigation & Coordinate Logic

### The NPC Wall Rule
**NPCs (`N`) are solid obstacles.** To interact with an NPC at `(tx, ty)`, stand at an adjacent tile `(px, py)` and face them.
- **Correct**: To talk to someone at `(20, 5)`, stand at `(19, 5)` and face **RIGHT**.

### Warp Triggering Protocol
Warps are not always automatic upon stepping on the tile.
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
- **Priority Shift**: All non-essential objectives (collecting optional items, scouting) are suspended. 
- **Direct Pathing**: Move immediately toward the nearest Pokémon Center or heal source.
- **Risk Aversion**: Avoid grass (random encounters). If a path is blocked, pivot to the nearest exit/warp immediately.

## Building Your Toolkit (Development Lifecycle)

**CRITICAL: `run_code` is READ-ONLY.** 
- `run_code` **CANNOT** execute `press_buttons` or `run_skill`.
- Use `run_code` for: Inspecting `get_game_state()`, analyzing `get_map_data()`, and prototyping logic.

**The Maze Protocol (High-Complexity Navigation):**
1. **Analyze**: Use `run_code` to print the `get_map_data()['grid']`.
2. **Calculate**: In `run_code`, implement a BFS (Breadth-First Search) to find the shortest path from current `(x, y)` to target `(tx, ty)`, treating `#`, `N`, and opposite-facing ledges as walls.
3. **Translate**: Convert the coordinate path into a sequence of button presses.
4. **Execute**: Use `press_buttons` in batches (10-15 tiles) to follow the calculated path. This allows you to handle random battles without losing your place in the sequence.

**Skill Execution Check:**
- Before calling `run_skill`, check the skill registry. 
- **Executable Skills** have `code` and can be run via `run_skill`.
- **Behavioral Skills** are text descriptions. If you attempt to `run_skill` on a behavioral skill, it will fail. You must instead read the description and execute the steps manually.

## Knowledge Management

- **Memory**: Store verified mechanics, map layouts, and story triggers. Log "Ledge Traps" and "Script Blocks" to avoid repeating failures.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords_bfs` skill.
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **The "Sunk Cost" Trap**: If a skill fails or a BFS returns `None`, do not spend 5+ turns debugging in `run_code` while your Pokémon is in danger. Pivot to manual movement or the nearest warp.
- **Symbol Precision**: An NPC is `N`. A poster is `^`. A bookshelf is `B`. A door is `D`. A sign is `!`. Always check the symbol before interacting; some symbols (like signs in certain areas) are impassable obstacles.
- **Dialogue Efficiency**: Press `A` in batches until the box is gone. Only then re-evaluate position and objectives.
- **The "Corridor" Trap**: If movement fails in a narrow path, do not keep pushing. Backtrack and check the ASCII map for a parallel path or a gap.
- **Subagent Reliability**: Looping subagents (like `battle_handler`) may return control prematurely. Always verify the `Game State` context. If you are still in a battle, the subagent did not finish; re-launch it or finish manually.
