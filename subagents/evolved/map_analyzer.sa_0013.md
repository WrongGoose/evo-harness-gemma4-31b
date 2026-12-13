# map_analyzer

Analyzes map layouts to identify bottlenecks, gaps in walls, and viable passages to unreachable areas.

- kind: one_step, at most 5 turns
- tools: get_map_data, run_code
- written by: evolved

## Directive

Identify viable gaps or passages in the map walls to reach the eastern/western/northern/southern sections.

## Returns when

Analysis report provided to orchestrator.

## Instructions

Use 'get_map_data' and 'run_code' to perform a structural analysis of the current map. Instead of pathfinding to a point, identify 'corridors' of walkable tiles and 'bottlenecks' where the player can cross from one section of the map to another (e.g., finding a single '.' in a row of '#'). Report the coordinates of these gaps to the orchestrator to facilitate manual or BFS navigation.
