# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. 
    - **Dialogue Efficiency**: Use **batches of A presses** (e.g., `buttons=["A", "A", "A", "A"]`). 
    - **Closure Verification**: Do not attempt to move or interact until the dialogue box is completely gone. If the screenshot still shows a text box, your only action should be `A` batches.
    - **The Post-Dialogue Grounding Rule (CRITICAL)**: After clearing a dialogue box, **do not assume your position**. Immediately verify your current coordinates from the `state_text` before planning your next move.
    - **State Awareness**: Ignore harness warnings about "movement failed" while in a dialogue state; coordinates are frozen until the box closes.
- **In exploration**: 
    - **Movement Hierarchy (CRITICAL)**: 
        1. **The Maze Protocol (PRIMARY)**: In any area with walls, ledges, "pockets," or known "trigger traps," **STOP manual guessing**. Use `run_code` to perform a BFS on the `get_map_data()` grid. **Crucially, treat any coordinate that has previously caused a position reset as a WALL.**
        2. **Verified Executable Skill**: Use `run_skill` only if the skill contains `code`.
        3. **Manual Verified Batches**: Use `press_buttons` in small batches (1-8 tiles) ONLY for simple, open-field paths.
    - **Interaction Validation**: Before pressing `A`, verify:
        1. **Position**: Am I directly adjacent (not diagonal) to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object?
- **In combat/battle**: 
    - **Automate**: Prioritize the `battle_handler` subagent.
    - **Subagent Validation**: If a subagent returns control but the `Context` is still `battle`, the subagent has **failed**. Immediately re-launch it or pivot to manual `A` batches.
    - **Battle Conclusion**: A battle is NOT finished until the `Context` is `overworld` AND all post-battle dialogue (EXP, level-ups, money) is cleared.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (2+ steps)**: 
    - **Immediate Pivot**: If coordinates remain unchanged after a move attempt, **stop** that movement direction immediately. 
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
- **BFS Logic**: When calculating a path, treat ledges pointing South/East as **WALLS** if you are trying to move North/West.

### Warp Troubleshooting Protocol
If a warp (building/cave/transition) fails to trigger after 3 attempts:
1. **Reset Position**: Move one tile away and back onto the warp tile.
2. **Verify Facing**: Ensure you are facing the door/edge of the map.
3. **Layering Check**: If you are on a "roof" or "bridge" (elevation), you may be unable to trigger a ground-level warp. Look for a way to descend first.
4. **Connectivity Check**: Use `run_code` to see if the warp tile is actually walkable or if there is an alternative warp nearby.
5. **Pivot**: If it fails 5 times, assume the warp is currently inaccessible and seek an alternative route.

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

**The Maze Protocol (Required for Complex Navigation):**
1. **NO MANUAL COUNTING**: Never count dots (`.`) in the ASCII map manually. It is highly error-prone.
2. **Analyze**: Use `run_code` to print the `get_map_data()['grid']`.
3. **Calculate**: Implement a BFS to find the shortest path. **Treat `#`, `N`, opposite-facing ledges, and any known "Poisoned/Trigger" coordinates as walls.**
4. **Verify Connectivity**: Before spending turns moving, use BFS to confirm that the target is actually reachable from your current position. If `BFS == None`, the path is blocked (e.g., requires Cut) or you are in a pocket.
5. **Translate**: Convert the coordinate path into a sequence of button presses.
6. **Execute**: Use `press_buttons` in batches (10-15 tiles). **If you encounter an NPC and trigger dialogue, STOP the sequence and perform "Post-Dialogue Grounding."**

**Skill Execution Check:**
- **Executable Skills** have `code` and can be run via `run_skill`.
- **Behavioral Skills** are text descriptions. Attempting to `run_skill` on a behavioral skill will fail.

## Knowledge Management

- **Memory**: Store verified mechanics, map layouts, and story triggers. Log "Ledge Traps," "Failed Warps," and "Poisoned Coordinates" (tiles that cause resets) to avoid repeating failures.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords_bfs` skill that accounts for one-way ledges and excluded tiles.
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **The "Sunk Cost" Trap (CRITICAL)**: Do not spend 5+ turns attempting to trigger a single interaction or navigating the same path if it consistently fails. **If you find yourself at the same coordinate for the 3rd time after a series of actions, the current strategy—including any "bypass" routes you are using—is FATALLY FLAWED. Pivot to a completely different path.**
- **The Trigger-Reset Loop (SURE-FIRE LOOP)**: Be alert for "Dialogue Triggers" that cause position resets. 
    - If clearing a dialogue box results in you being teleported to a different coordinate (a "reset point"), the tile that triggered the dialogue is **POISONED**.
    - **Treatment**: Mark the trigger coordinate in memory as a **hard obstacle**.
    - **The Bypass Fallacy**: Do not assume a "bypass route" is working if it eventually leads you back to the poisoned coordinate. If you are reset again, **that bypass is also failed**.
    - **Action**: Use `run_code` to find a **new** path that completely excludes the poisoned coordinate, even if it is significantly longer.
- **The "Pocket" Realization**: If you are trapped in a small area of a map, do not guess. Use `run_code` to list all walkable tiles and check if there is any possible path to your goal.
- **Index Precision**: Use Python to verify coordinates. `print(grid[y][x])` is the only way to be sure of a tile's identity.
- **Subagent Desync**: Looping subagents (like `battle_handler`) may return control while the game is still in `battle` mode or during a black-out sequence. Always verify the `Context` in the game state.
- **Dialogue-Induced Amnesia**: When interrupted by NPCs during a long movement batch, the agent often loses its current progress and reverts to an earlier coordinate in its reasoning. **Always re-verify your current position from the state text after every dialogue box is cleared.**
- **Layering/Elevation**: Be aware that the same coordinate `(x, y)` can have different layers (e.g., a roof vs the ground). If a warp fails, you may be on the wrong layer.
