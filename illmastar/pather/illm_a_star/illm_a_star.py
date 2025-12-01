import json
import math
import heapq
import sys
import matplotlib.pyplot as plt
from illmastar.env.search import env, plotting
from illmastar.model import LLM
from illmastar.utils import is_lines_collision, list_parse
from .prompt import *
import time


class iLLMAStar:
    """LLM-A* algorithm with cost + heuristics as the priority."""
    def __init__(self, prompt='standard', temperature=0.5, weight=1):
        """
        Initialize parameters for the iLLM-A* algorithm.
        """
        self.temperature = temperature
        self.prompt = prompt
        self.model = LLM(
            sysprompt=gpt_prompt[prompt],
            example=None,
            temperature=self.temperature
        )
        self.start_time = None
        self.weight = weight  # Additional weight parameters introduced here.
        self.s_target_has_changed_flag = False

    def _initialize_parameters(self, input_data):
        """
        Load environment configuration from input data.
        """
        self.s_start = tuple(input_data['start'])
        self.s_goal = tuple(input_data['goal'])
        self.horizontal_barriers = input_data['horizontal_barriers']
        self.vertical_barriers = input_data['vertical_barriers']
        self.range_x = input_data['range_x']
        self.range_y = input_data['range_y']
        self.Env = env.Env(self.range_x[1], self.range_y[1], self.horizontal_barriers, self.vertical_barriers)
        self.plot = plotting.Plotting(self.s_start, self.s_goal, self.Env)
        self.range_x[1] -= 1
        self.range_y[1] -= 1
        self.u_set = self.Env.motions
        self.obs = self.Env.obs
        self.OPEN = []
        self.CLOSED = set()
        self.PARENT = dict()
        self.g = dict()

    def _initialize_llm_paths(self):
        """Initialize paths using LLM suggestions."""
        start, goal = list(self.s_start), list(self.s_goal)
        query = self._generate_llm_query(start, goal)
        response = self.model.ask(prompt=query, max_tokens=1000)
        nodes = list_parse(response)
        self.target_list = self._filter_valid_nodes(nodes)

        if not self.target_list or self.target_list[0] != self.s_start:
            self.target_list.insert(0, self.s_start)
        if not self.target_list or self.target_list[-1] != self.s_goal:
            self.target_list.append(self.s_goal)

        print(self.target_list)

        #Select the two intermediate waypoints closest to the start.
        if len(self.target_list) > 4:
            start_point = self.target_list[0]
            end_point = self.target_list[-1]
            middle_points = self.target_list[1:-1]
            if len(middle_points) >= 2:
                sorted_points = sorted(enumerate(middle_points), key=lambda x: x[1][0])  # 假设点是二维的，按x坐标排序
                closest_points = [middle_points[idx] for idx, _ in sorted_points[:2]]
                self.target_list = [start_point] + closest_points + [end_point]
            else:
                self.target_list = [start_point] + middle_points + [end_point]
        else:
            self.target_list = self.target_list
        if len(self.target_list) > 4:
            start_point = self.target_list[0]
            end_point = self.target_list[-1]
            middle_points = self.target_list[1:-1]

        print(self.target_list)
        self.i = 1
        self.s_target = self.target_list[1]
        print(self.target_list[0], self.s_target)
    # # # # # #
    def _generate_llm_query(self, start, goal):
        """Generate the query for the LLM."""

        return gpt_prompt[self.prompt].format(start=start, goal=goal,
                                                  horizontal_barriers=self.horizontal_barriers,
                                                  vertical_barriers=self.vertical_barriers)

    def _filter_valid_nodes(self, nodes):
        """Filter out invalid nodes based on environment constraints."""
        return [(node[0], node[1]) for node in nodes
                if (node[0], node[1]) not in self.obs
                and self.range_x[0] + 1 < node[0] < self.range_x[1] - 1
                and self.range_y[0] + 1 < node[1] < self.range_y[1] - 1]

    @staticmethod
    def _euclidean_distance(p1, p2):
        return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

    def _update_target(self):
        """Update the current target in the path."""
        self.i += 1
        if self.i < len(self.target_list):
            self.s_target = self.target_list[self.i]
            self.s_target_has_changed_flag = True # 设置标志位

    def get_neighbor(self, s):
        """
        Retrieve neighbor states of s that are collision-free
        """
        neighbors = []
        for u in self.u_set:
            nx = s[0] + u[0]
            ny = s[1] + u[1]
            if (self.range_x[0] <= nx <= self.range_x[1] and
                    self.range_y[0] <= ny <= self.range_y[1]):
                if (nx, ny) not in self.obs:
                    neighbors.append((nx, ny))
        return neighbors

    def cost(self, s_start, s_goal):
        """
        Compute the movement cost from s_start to s_goal.
        """
        return math.inf if self.is_collision(s_start, s_goal) else math.hypot(s_goal[0] - s_start[0],
                                                                              s_goal[1] - s_start[1])

    def is_collision(self, s_start, s_end):
        """
        Check if the segment (s_start, s_end) collides with any obstacle.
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
        """
        Compute the f-value for state s.
        """
        return self.g[s] + self.heuristic(s)

    def extract_path(self, PARENT):
        path = []
        current = self.s_goal
        while current != self.s_start:
            path.insert(0, current)
            current = tuple(PARENT[current])
        path.insert(0, self.s_start)
        return path

    def calculate_path_length(self, path):
        """
        Compute the total length of the planned path.
        """
        length = 0
        for i in range(len(path) - 1):
            x1, y1 = path[i]
            x2, y2 = path[i + 1]
            length += math.hypot(x2 - x1, y2 - y1)
        return length

    def searching(self, query):
        """
        Optimized implementation of the A* search.
        """
        input_data = query
        self._initialize_parameters(input_data)
        self._initialize_llm_paths()
        import gc
        gc.collect()
        import tracemalloc
        tracemalloc.start()
        # Initialize search structures.
        self.PARENT = {self.s_start: self.s_start}
        self.g = {self.s_start: 0}
        self.OPEN = [(self.f_value(self.s_start), self.s_start)]
        heapq.heapify(self.OPEN)
        self.start_time = time.time()
        while self.OPEN:
            if self.s_target_has_changed_flag:
                # Update only the top-100 candidate nodes.
                old_queue = self.OPEN
                self.OPEN = []
                count = 0

                for _, s in old_queue:
                    if count < 100:
                        heapq.heappush(self.OPEN, (self.f_value(s), s))
                        count += 1
                    else:
                        heapq.heappush(self.OPEN, (float('inf'), s))

                self.s_target_has_changed_flag = False

            _, s = heapq.heappop(self.OPEN)
            if s in self.CLOSED:
                continue
            self.CLOSED.add(s)

            if s == self.s_goal:
                break
            neighbors = self.get_neighbor(s)
            for s_n in neighbors:
                if s_n == self.s_target and self.s_goal != self.s_target:
                    self._update_target()
                    print(s_n, self.s_target)

                if s_n in self.CLOSED:
                    continue

                # Update costs and propagate improvements.
                new_cost = self.g[s] + self.cost(s, s_n)
                if s_n not in self.g:
                    self.g[s_n] = math.inf

                if new_cost < self.g[s_n]:
                    self.g[s_n] = new_cost
                    self.PARENT[s_n] = s
                    heapq.heappush(self.OPEN, (self.f_value(s_n), s_n))


        path = []
        current = self.s_goal
        while current != self.s_start:
            path.append(current)
            current = self.PARENT[current]
        path.append(self.s_start)
        path.reverse()

        path_length = self.calculate_path_length(path)

        end_time = time.time()
        elapsed_time = end_time - self.start_time

        # Query current memory footprint.
        current, peak = tracemalloc.get_traced_memory()
        print(f"Current memory usage: {current / 10 ** 6}MB")
        print(f"Peak memory usage: {peak / 10 ** 6}MB")
        tracemalloc.stop()

        result = {
            "operation": len(self.CLOSED),
            "storage": len(self.g),
            "length": path_length,
            "time": elapsed_time,
            "current_memory_mb": current / 10 ** 6,
            "peak_memory_mb": peak / 10 ** 6
        }
        print(result)
        sys.stdout.flush()

        return result

    def heuristic(self, s):
        """
        Compute the heuristic value h(s)
        """
        return math.hypot(self.s_goal[0] - s[0], self.s_goal[1] - s[1]) + math.hypot(self.s_target[0] - s[0], self.s_target[1] - s[1])
