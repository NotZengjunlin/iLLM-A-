Abstract
------
Path planning in grid maps, arising from various applications, has garnered significant attention. Existing methods, such as A*, Dijkstra, and their variants, work well for small-scale maps but fail to address large-scale ones due to high search time and memory consumption. Recently, Large Language Models (LLMs) have shown remarkable performance in path planning but still suffer from spatial illusion and poor planning performance. Among all the works, LLM-A* [1] leverages LLM to generate a series of waypoints and then uses A* to plan the paths between the neighboring waypoints. In this way, the complete path is constructed. However, LLM-A* still suffers from high computational time for large-scale maps. To fill this gap, we conducted a deep investigation into LLM-A* and found its bottleneck, resulting in limited performance. Accordingly, we design an innovative LLM-enhanced algorithm, abbr. as iLLM-A*. iLLM-A* includes 3 carefully designed mechanisms, including the optimization of A*, an incremental learning method for LLM to generate high-quality waypoints, and the selection of the appropriate waypoints for A* for path planning. Finally, a comprehensive evaluation on various grid maps shows that, compared with LLM-A*, iLLM-A* 1) achieves more than 1000× speedup on average, and up to 2349.5× speedup in the extreme case, 2) saves up to 58.6% of the memory cost, 3) achieves both obviously shorter path length and lower path length standard deviation.

Directory Structure
------
    .
    ├── illm_a_star
    │   ├── env
    │   │   └── search
    │   │       ├── __init__.py
    │   │       ├── env.py
    │   │       ├── plotting.py
    │   │       └── model.py
    │   ├── model
    │   │   └── llm
    │   │       ├── __init__.py
    │   │       └── llm.py
    │   ├── pather
    │   │   ├── a_star
    │   │   │   ├── __init__.py
    │   │   │   └── a_star.py
    │   │   └── illm_a_star
    │   │       ├── __init__.py
    │   │       ├── illm_a_star.py
    │   │       └── prompt.py
    │   └── utils
    │       ├── __init__.py
    │       ├── filter.py
    │       └── utils.py
    │   ├── __init__.py
    │   └── version.py
    └── main.py

## 🚀 Main File
```python
from illmastar.pather.illm_a_star.illm_a_star import iLLMAStar
from illmastar.pather.a_star.a_star import AStar

#Replace with actual map JSON for planned experiments
map_data = {
  "start": [40, 40],
  "goal": [360, 360],
  "size": [400, 400],
  "horizontal_barriers": [
    [90, 0, 80], [150, 220, 380], [220, 90, 200], [280, 130, 320], [15, 60, 80],
    ...
  ],
  "vertical_barriers": [
    [80, 120, 250], [180, 20, 80], [250, 200, 350], [330, 250, 390], [320, 120, 200],
    ...
  ],
  "range_x": [0, 400],
  "range_y": [0, 400]
}

astar = AStar().searching(query=map_data)#A_star for path planning
llm = iLLMAStar(prompt='standard').searching(query=map_data)#iLLM_A_Star for path planning
```

## 💫 illustration
---

### Leveraging Large Models for Reasoning：
> Please replace placeholders such as `LLM_ENDPOINT`, `sk-ollama-LLM_API_TOKEN`, and `API_KEY`.  
> The provided `base_url` is for DashScope's online inference service and should be replaced if necessary.
#### Option 1: Query the in-house LLM (qwen2.5:32b)

```python
url = "LLM_ENDPOINT"
headers = {
    "Authorization": "Bearer sk-ollama-LLM_API_TOKEN"  # Bearer Token
}
```

#### Option 2: Query the planning API for online inference

```python
api_key = "API_KEY"           # Replace with your API_KEY
base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1 "
```

---






