from math import inf, sqrt, hypot
import heapq
import tracemalloc

from illmastar.env.search import env, plotting
from illmastar.utils import is_lines_collision
import time

class AStar:
    """
    AStar set the cost + heuristics as the priority
    """

    def __init__(self):
        self.i = 0
        self.target_list = []

    def searching(self, query):
        """
        :return: path, visited order with optimized memory usage
        """
        # Parameter initialization section
        self.s_start = (query['start'][0], query['start'][1])
        self.s_goal = (query['goal'][0], query['goal'][1])

        self.horizontal_barriers = query['horizontal_barriers']
        self.vertical_barriers = query['vertical_barriers']
        self.range_x = query['range_x']
        self.range_y = query['range_y']
        self.Env = env.Env(self.range_x[1], self.range_y[1], self.horizontal_barriers, self.vertical_barriers)
        self.range_x[1] -= 1
        self.range_y[1] -= 1
        self.u_set = self.Env.motions
        self.obs = self.Env.obs
        import gc
        gc.collect()
        tracemalloc.start()

        # Data structure initialization
        self.OPEN = []
        self.CLOSED = set()  # Use a set to accelerate membership tests
        self.PARENT = {self.s_start: self.s_start}
        self.g = {self.s_start: 0}

        # Use a one-time heapify operation
        heapq.heappush(self.OPEN, (self.f_value(self.s_start), self.s_start))

        self.start_time = time.time()

        count = 0
        while self.OPEN:
            count += 1
            _, s = heapq.heappop(self.OPEN)
            if s in self.CLOSED:
                continue
            self.CLOSED.add(s)

            if s == self.s_goal:
                break

            # Optimize neighbor-node processing
            neighbors = self.get_neighbor(s)
            for s_n in neighbors:
                s_n = tuple(s_n)
                if s_n in self.CLOSED:
                    continue
                if s_n in self.g:
                    new_cost = self.g[s] + self.cost(s, s_n)
                    if new_cost >= self.g[s_n]:
                        continue
                else:
                    self.g[s_n] = inf
                    new_cost = self.g[s] + self.cost(s, s_n)

                # Update data structures only when necessary
                self.g[s_n] = new_cost
                self.PARENT[s_n] = s
                heapq.heappush(self.OPEN, (self.f_value(s_n), s_n))
        path = []
        s = self.s_goal
        while s != self.s_start:
            path.append(s)
            s = self.PARENT[s]
        path.append(self.s_start)
        path.reverse()
        # Compute path length
        path_length = sum(self._euclidean_distance(path[i], path[i + 1]) for i in range(len(path) - 1))

        # Retrieve memory usage statistics
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        end_time = time.time()
        elapsed_time = end_time - self.start_time
        if hasattr(self, '_collision_cache'):
            self._collision_cache.clear()

        result = {
            "operation": count,
            "storage": len(self.g),
            "length": path_length,
            "time": elapsed_time,
            "memory_current_MB": current / (1024 * 1024),
            "memory_peak_MB": peak / (1024 * 1024)
        }
        print(result)

        return result
    @staticmethod
    def _euclidean_distance(p1, p2):
        return sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

    def updated_queue(self):
        queue = []
        for _, s in self.OPEN:
            heapq.heappush(queue, (self.f_value(s), s))
        return queue

    def get_target(self):
        self.i += 1
        if self.i < len(self.target_list):
            self.s_target = self.target_list[self.i]

    def get_neighbor(self, s):
        neighbors = []
        for u in self.u_set:
            nx = s[0] + u[0]
            ny = s[1] + u[1]
            if (self.range_x[0] <= nx <= self.range_x[1] and
                    self.range_y[0] <= ny <= self.range_y[1]):
                neighbors.append((nx, ny))
        return neighbors

    def cost(self, s_start, s_goal):
        if self.is_collision(s_start, s_goal):
            return inf
        return hypot(s_goal[0] - s_start[0], s_goal[1] - s_start[1])

    def is_collision(self, s_start, s_end):
        """
        Check whether the segment (s_start, s_end) collides with any obstacle.
        """
        min_x = min(s_start[0], s_end[0])
        max_x = max(s_start[0], s_end[0])
        min_y = min(s_start[1], s_end[1])
        max_y = max(s_start[1], s_end[1])

        line1 = [s_start, s_end]

        for h in self.horizontal_barriers:
            barrier_y = h[0]
            barrier_x1 = h[1]
            barrier_x2 = h[2]
            if min_y <= barrier_y <= max_y and max(barrier_x1, barrier_x2) >= min_x and min(barrier_x1,
                                                                                            barrier_x2) <= max_x:
                if is_lines_collision(line1, [[barrier_x1, barrier_y], [barrier_x2, barrier_y]]):
                    return True

        for v in self.vertical_barriers:
            barrier_x = v[0]
            barrier_y1 = v[1]
            barrier_y2 = v[2]
            if min_x <= barrier_x <= max_x and max(barrier_y1, barrier_y2) >= min_y and min(barrier_y1,
                                                                                            barrier_y2) <= max_y:
                if is_lines_collision(line1, [[barrier_x, barrier_y1], [barrier_x, barrier_y2]]):
                    return True

        return False

    def f_value(self, s):
        return self.g[s] + self.heuristic(s)

    def extract_path(self, PARENT):
        path = [self.s_goal]
        s = self.s_goal

        while True:
            s = PARENT[s]
            path.append(s)

            if s == self.s_start:
                break

        return list(path)

    def heuristic(self, s):
        goal = self.s_goal
        return hypot(goal[0] - s[0], goal[1] - s[1])
