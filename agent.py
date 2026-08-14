# agent.py
class GreedyGridAgent:
    """A simple reflex agent that follows strict condition-action rules."""
    # for example, if it smells food, it moves towards it; if it hits a wall, it turns left.
    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']
        self.toxic_traps = set({(2, 3), (4, 1), (5, 5)})
        self.heading = 'Right'
        self.visited_cells = set()
        self.last_action = None
        self.last_position = None

# this agent is designed to be a simple reflex agent that reacts to immediate percepts. 
# It does not maintain a complex internal state or plan ahead, 
# but it does keep track of visited cells to avoid revisiting them unnecessarily.
    def _turn_left(self, direction: str) -> str:
        turn_map = {'Up': 'Left', 'Left': 'Down', 'Down': 'Right', 'Right': 'Up'}
        return turn_map[direction]

    def _turn_right(self, direction: str) -> str:
        turn_map = {'Up': 'Right', 'Right': 'Down', 'Down': 'Left', 'Left': 'Up'}
        return turn_map[direction]

    def _next_position(self, pos, direction):
        x, y = pos
        if direction == 'Up':
            return (x, y + 1)
        if direction == 'Down':
            return (x, y - 1)
        if direction == 'Left':
            return (x - 1, y)
        return (x + 1, y)

    def sense_and_act(self, percept: dict) -> str:
        pos = tuple(percept['agent_pos']) if 'agent_pos' in percept else None
        if pos is not None:
            self.visited_cells.add(pos)
            self.last_position = pos

        self.last_percept = percept

        if percept.get('smells_food'):
            self.last_action = self.heading
            return self.last_action

        if percept.get('hit_wall'):
            if pos is not None:
                left_cell = self._next_position(pos, self._turn_left(self.heading))
                if left_cell in self.visited_cells:
                    self.heading = self._turn_right(self.heading)
                else:
                    self.heading = self._turn_left(self.heading)
            else:
                self.heading = self._turn_left(self.heading)
            self.last_action = self.heading
            return self.last_action

        self.last_action = self.heading
        return self.last_action

# The `SimpleReflexAgent` class is a basic reflex agent that reacts to immediate percepts without maintaining a complex internal state. 
# It keeps track of its current direction, visited cells, last action, and last position. 
# The agent can turn left or right based on the percepts it receives, and it avoids revisiting cells it has already been to. 
# If it detects food in its current location, it will move in its current direction. 
# If it encounters a wall or has hit a wall, it will decide whether to turn left or right based on the presence of walls and previously visited cells.
class SimpleReflexAgent:
    """A simple reflex agent that reacts only to immediate percepts."""

    def __init__(self):
        self.direction = 'Up'
        self.visited_cells = set()
        self.last_action = None
        self.last_position = None

    def _turn_left(self, direction: str) -> str:
        turn_map = {'Up': 'Left', 'Left': 'Down', 'Down': 'Right', 'Right': 'Up'}
        return turn_map[direction]

    def _turn_right(self, direction: str) -> str:
        turn_map = {'Up': 'Right', 'Right': 'Down', 'Down': 'Left', 'Left': 'Up'}
        return turn_map[direction]

    def _next_position(self, pos, direction):
        x, y = pos
        if direction == 'Up':
            return (x, y + 1)
        if direction == 'Down':
            return (x, y - 1)
        if direction == 'Left':
            return (x - 1, y)
        return (x + 1, y)

    def sense_and_act(self, percept: dict) -> str:
        pos = tuple(percept['agent_pos']) if 'agent_pos' in percept else None
        if pos is not None:
            self.visited_cells.add(pos)
            self.last_position = pos

        if percept.get('food_here'):
            self.last_action = self.direction
            return self.last_action

        if pos is not None:
            ahead_cell = self._next_position(pos, self.direction)
            if percept.get('wall_ahead') or percept.get('hit_wall') or ahead_cell in self.visited_cells:
                if not percept.get('wall_left', False):
                    left_cell = self._next_position(pos, self._turn_left(self.direction))
                    if left_cell not in self.visited_cells:
                        self.direction = self._turn_left(self.direction)
                    else:
                        self.direction = self._turn_right(self.direction)
                elif not percept.get('wall_right', False):
                    self.direction = self._turn_right(self.direction)
                else:
                    self.direction = self._turn_right(self.direction)
            else:
                self.direction = self.direction
        else:
            self.direction = self._turn_left(self.direction)


        self.last_action = self.direction
        return self.last_action


class ModelBasedAgent:
    """A reflex agent with minimal internal state to avoid repeating the same failed move."""

    def __init__(self):
        self.direction = 'Up'
        self.last_turn = None
        self.visited_cells = set()
        self.last_position = None

    def _turn_left(self, direction: str) -> str:
        turn_map = {'Up': 'Left', 'Left': 'Down', 'Down': 'Right', 'Right': 'Up'}
        return turn_map[direction]

    def _turn_right(self, direction: str) -> str:
        turn_map = {'Up': 'Right', 'Right': 'Down', 'Down': 'Left', 'Left': 'Up'}
        return turn_map[direction]

    def _next_position(self, pos, direction):
        x, y = pos
        if direction == 'Up':
            return (x, y + 1)
        if direction == 'Down':
            return (x, y - 1)
        if direction == 'Left':
            return (x - 1, y)
        return (x + 1, y)

    def sense_and_act(self, percept: dict) -> str:
        pos = tuple(percept['agent_pos']) if 'agent_pos' in percept else None
        if pos is not None:
            self.visited_cells.add(pos)
            self.last_position = pos

        if percept.get('wall_ahead') or percept.get('hit_wall'):
            if pos is not None:
                left_cell = self._next_position(pos, self._turn_left(self.direction))
                if left_cell in self.visited_cells:
                    self.direction = self._turn_right(self.direction)
                else:
                    self.direction = self._turn_left(self.direction)
            elif self.last_turn == 'Left':
                self.direction = self._turn_left(self._turn_left(self.direction))
            else:
                self.direction = self._turn_left(self.direction)
            self.last_turn = 'Left'
            return self.direction

        return self.direction


class SearchAgent:
    """A simple BFS-based planning agent for static grid worlds."""

    def bfs_search(self, start_pos, goal_pos, walls, grid_size):
        from collections import deque

        start = tuple(start_pos)
        goal = tuple(goal_pos)
        rows, cols = grid_size
        queue = deque([start])
        parents = {start: None}
        actions = {}

        while queue:
            current = queue.popleft()
            if current == goal:
                break

            x, y = current
            for action, (dx, dy) in [('Up', (0, 1)), ('Down', (0, -1)), ('Left', (-1, 0)), ('Right', (1, 0))]:
                nxt = (x + dx, y + dy)
                if not (0 <= nxt[0] < cols and 0 <= nxt[1] < rows):
                    continue
                if nxt in walls or nxt in parents:
                    continue
                parents[nxt] = current
                actions[nxt] = action
                queue.append(nxt)

        if goal not in parents:
            return []

        path = []
        cursor = goal
        while parents[cursor] is not None:
            prev = parents[cursor]
            action = actions[cursor]
            path.append(action)
            cursor = prev
        path.reverse()
        return path


