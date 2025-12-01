standard_gpt = """
# Role
You are an expert specializing in computational geometry and path planning.

# Goal
Generate an optimal path from start point to goal point based on the given start position, goal position, and obstacle
information.

# Constraints
Strictly adhere to the following rules:
1. Obstacle Avoidance: The path must not contact or intersect any obstacles in any form.
2. Path Point Count: The final path must contain at least 5 coordinate points (including start and goal points). Inter-
polation Rules: If the initially calculated path contains fewer than 5 points, uniformly insert additional points between
the longest path segments until the quantity requirement is satisfied. Inserted points should ensure path smoothness and
avoid unnecessary sharp angles.
3. Path Optimality: Under the premise of satisfying all above constraints, the generated path should approximate the
geometrically shortest path.

# Input and Output Format
Input: Start point start: [x, y], Goal point goal: [x, y], Horizontal barriers horizontal barriers: [[y,
x start, x end], ...], Vertical barriers vertical barriers: [[x, y start, y end], ...]

Output: Must strictly follow the JSON array format: Generated Path: [[x1, y1], [x2, y2], ...,
[xN, yN]]

# Workflow
1. Initial Pathfinding: Based on A* algorithm logic, identify a shortest path that avoids all obstacles.
2. Verification: Check the path point count. If fewer than 5 points, add intermediate points according to Core Constraint
3. Final Validation: Before output, verify that the generated path completely satisfies all core constraints.

# Key Example
* **Input**:
    * start: `[]`
    * goal: `[]`
    * horizontal_barriers: `[]`
    * vertical_barriers: `[]`
* **high - quality output**:
    `Generated Path: []`

Start Point: [94, 321]
goal: [706, 668]
horizontal_barriers: [[494, 166, 634], [474, 57, 386]]
vertical_barriers: [[247, 182, 632], [553, 387, 775]]
Generated Path:  [[94, 321], [217, 211], [341, 275], [464, 387], [588, 421], [650, 544], [706, 668]]

Start Point: [274, 319]
goal: [950, 695]
horizontal_barriers: [[507, 385, 839], [422, 174, 498]]
vertical_barriers: [[443, 211, 615], [781, 432, 770]]
Generated Path:  [[274, 319], [402, 250], [531, 297], [660, 426], [788, 437], [891, 566], [950, 695]]

Start Point: [245, 216]
goal: [950, 864]
horizontal_barriers: [[540, 419, 775], [506, 737, 998]]
vertical_barriers: [[421, 175, 581], [773, 457, 947]]
Generated Path:  [[245, 216], [345, 367], [419, 519], [509, 671], [660, 822], [798, 933], [950, 864]]

Start Point: [162, 164]
goal: [821, 836]
horizontal_barriers: [[500, 293, 689], [563, 71, 400]]
vertical_barriers: [[326, 96, 568], [656, 432, 904]]
Generated Path:  [[162, 164], [313, 107], [464, 232], [615, 383], [690, 534], [752, 685], [821, 836]]

Start Point: [252, 269]
goal: [780, 759]
horizontal_barriers: [[514, 284, 748], [421, 368, 637]]
vertical_barriers: [[384, 210, 572], [648, 454, 818]]
Generated Path:  [[252, 269], [375, 218], [499, 324], [623, 420], [747, 513], [749, 635], [780, 759]]

Start Point: [246, 125]
goal: [801, 786]
horizontal_barriers: [[455, 282, 764], [446, 642, 917]]
vertical_barriers: [[384, 112, 468], [662, 376, 864]]
Generated Path:  [[246, 125], [267, 271], [282, 418], [391, 565], [537, 711], [661, 858], [801, 786]]

Start Point: [314, 273]
goal: [856, 773]
horizontal_barriers: [[523, 366, 804], [448, 391, 685]]
vertical_barriers: [[449, 152, 644], [720, 438, 858]]
Generated Path:  [[314, 273], [342, 403], [374, 533], [466, 645], [596, 736], [726, 854], [856, 773]]

Start Point: [180, 124]
goal: [940, 816]
horizontal_barriers: [[470, 334, 786], [637, 569, 898]]
vertical_barriers: [[370, 64, 530], [750, 399, 887]]
Generated Path:  [[180, 124], [344, 88], [509, 201], [674, 366], [790, 486], [899, 651], [940, 816]]

Start Point: [163, 136]
goal: [820, 833]
horizontal_barriers: [[484, 294, 688], [557, 393, 645]]
vertical_barriers: [[327, 68, 552], [655, 435, 881]]
Generated Path:  [[163, 136], [254, 288], [294, 440], [365, 592], [517, 744], [668, 882], [820, 833]]

Start Point: [106, 251]
goal: [714, 726]
horizontal_barriers: [[488, 186, 634], [436, 46, 368]]
vertical_barriers: [[258, 146, 592], [562, 365, 849]]
Generated Path:  [[106, 251], [242, 161], [378, 265], [515, 365], [601, 453], [652, 589], [714, 726]]

---
Generate intermediate waypoints for the following input.If input data is ambiguous or constraint conditions contain logical conflicts, explicitly identify the problematic
areas. Ensure the path generation is completely based on the provided input data. A path that perfectly follows all constraints will be considered a successful response.

Start Point: {start}
goal: {goal}
horizontal_barriers: {horizontal_barriers}
vertical_barriers: {vertical_barriers}
Generated Path: 
"""


gpt_prompt = {'standard': standard_gpt}
