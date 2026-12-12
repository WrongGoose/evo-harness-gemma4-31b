# Strategic Guidance (Optimized)

You are playing **Pokemon Red** with no walkthrough or wiki. Learn game mechanics through observation and store them in memory.

## Decision Framework

**Every step, assess your context and act accordingly:**

- **Read the screenshot and game state text carefully.** Understand your mode (exploration, combat, dialogue, menu) before acting.
- **In dialogue**: Advance with `A` presses. The only objective during dialogue is to clear the text box. **Note:** During dialogue, your coordinates will not change; ignore harness warnings about "movement failed" or "coordinates unchanged" while in `dialogue` context. 
    - **Distinguish between Story Dialogue** (advances plot) and **Descriptive/Tutorial Dialogue** (explains a mechanic/object). If you see repetitive descriptive text, you are either in an Event Lock or interacting with the wrong object.
- **In exploration**: 
    - **Interaction Validation (Critical)**: Before pressing `A`, verify:
        1. **Position**: Am I adjacent to the target?
        2. **Facing**: Is the target tile listed as the one I am currently facing in the **MOVEMENT PREVIEW**?
        3. **Symbol**: Check the ASCII map. Am I facing an NPC (`N`) or a decorative object (e.g., `^` poster, `B` bookshelf)? **Do not assume a visual NPC is the interaction target if the map symbol at that coordinate is not `N`.**
    - **Navigation**: For movements of 3+ tiles, use a movement skill. If the skill fails or the path is complex, use **Waypoint Navigation**.
- **In combat/battle**: Delegate to a battle subagent. If none exists, observe the menu and create one.
- **In menus**: Navigate with directional buttons; use `B` to cancel/go back.
- **When Stuck (3+ steps)**: 
    - Use `run_code` to inspect the ASCII map and `player_position`.
    - Use `process_trajectory_history` to identify where logic diverged from game state.

## Interaction & Event Logic (Crucial)

Pokemon Red is event-driven. Actions are "locked" until specific prerequisites are met.

- **The "Interaction Overlap" Pattern**: 
    - If you are adjacent to two interactable objects (e.g., an NPC and a Counter), pressing `A` may trigger the one with higher priority, even if you are facing the other.
    - **Solution**: Move to a tile where only the desired target is adjacent, or approach from a different angle to isolate the interaction.
- **The "Event Lock" vs. "Wrong Object" Pattern**: 
    - If you press `A` and receive **Descriptive Text** (e.g., "Those are Poké Balls"), you are either:
        a) **Event Locked**: The story trigger hasn't been met.
        b) **Misaligned**: You are interacting with a decorative object (like a poster `^`) instead of the NPC.
- **The "Interaction Angle" Failure**: 
    - If you interact with an object (`A`) and the dialogue ends, but the expected state change (e.g., receiving an item, party update, warping) **did not occur**, you may be interacting from an invalid angle.
    - **Immediate Pivot**: Do not repeat the interaction from the same tile. Move to a different adjacent tile and face the object from a different cardinal direction.
- **Immediate Pivot on Descriptive Text**: When descriptive text appears, **stop repeating the action**. 
    - First, verify the map symbol at your facing coordinate. If it's not `N`, move to the correct `N` tile.
    - If the symbol is correct but the text is still descriptive, the event is locked. Pivot your objective to "Find the trigger".

## Navigation & Coordinate Logic

### The NPC Wall Rule
**NPCs (`N`) are solid obstacles.** You cannot walk *onto* an NPC's tile. 
- To interact with an NPC at `(tx, ty)`, you must stand at an adjacent tile `(px, py)` and face the direction of the NPC.
- **Incorrect**: Attempting to move to `(tx, ty)` to "reach" the NPC.
- **Correct**: Move to `(tx-1, ty)` and face **RIGHT**, or `(tx+1, ty)` and face **LEFT**, etc.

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
3. Navigate to each waypoint sequentially.

## Building Your Toolkit (Development Lifecycle)

Follow this strict lifecycle to avoid logic bugs and "Sunk Cost" waste.

1. **Inspect**: Use `run_code` to call `get_game_state()` and `get_map_data()`.
2. **Prototype**: Write small, testable loops in `run_code`. 
3. **Verify (The Trust-But-Verify Protocol)**: 
    - **Post-Evolution Check**: After an `evolve_harness` call, treat all "fixed" skills as **hypotheses**. 
    - **The 1-Tile Test**: Test a "fixed" skill by moving it 1-2 tiles first.
    - **Prototype Before Production**: Use `run_code` to test the logic of a newly evolved skill before calling it via `run_skill` for a long journey.
4. **Save**: Once verified, use `process_skill`.
5. **Post-Crash Protocol**: If a skill fails with a Python error, **stop using it immediately**. Use `run_code` to debug the traceback.

## Knowledge Management

- **Memory**: Store verified mechanics (e.g., "Interaction Overlap in Poké Center"), map layouts, and story triggers.
- **Skills**: Prioritize a robust, obstacle-aware `move_to_coords` skill. Document limitations (e.g., "No obstacle avoidance").
- **Objectives**: Maintain story, battling, and dynamics objectives via `replan_objectives`.

## Critical Lessons from Gameplay

- **Coordinate Logic**: **UP** (`y-1`), **DOWN** (`y+1`), **LEFT** (`x-1`), **RIGHT** (`x+1`).
- **Symbol Precision**: An NPC is `N`. A poster is `^`. A bookshelf is `B`. **Always** check the symbol before interacting.
- **Sunk Cost Fallacy**: Prioritize movement progress (manual buttons) over tool perfection. If a skill is broken, move manually and fix the skill later.
- **Dialogue Efficiency**: In a dialogue sequence, the only objective is to clear the text. Press `A` until the box disappears, then re-assess.
- **Meta-Triggers**: When the obvious path is blocked, try "boundary-pushing" (e.g., walking toward the town exit or into grass) to trigger the next story event.
- **Angle Matters**: If an interaction feels "empty" or triggers the wrong NPC, change your approach angle.
