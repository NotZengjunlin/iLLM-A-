# iLLM-A*

## 📝 Abstract

Path planning in grid maps is a fundamental problem in a broad range of applications including robot and vehicle scheduling, navigation service, and human mobility modeling. Existing works primarily fall into traditional algorithms and learning-based algorithms:

* **Traditional algorithms:** Generally guarantee completeness or optimality but demand ultra-high computational and memory costs in large-scale maps.
* **Learning-based algorithms:** Exploit priors to reduce computation but rely on task-specific pretraining and face scalability issues.
* **Existing LLM-enhanced methods:** While LLMs have shown strong reasoning capacity, they often suffer from spatial illusion, unstable performance, long runtimes, and large memory occupation.

Observing both the advantages and limitations of the SOTA LLM-enhanced algorithms, we propose **iLLM-A***. This is an innovative LLM-enhanced efficient path planning algorithm designed for large-scale environments. iLLM-A* leverages the base LLM **without fine-tuning**, which bears the advantage of scalability.

## 🚀 Methodology

iLLM-A* addresses the limitations of SOTA methods by integrating four key modules:

1.  **Optimal Standard A***
2.  **Waypoint Generating by Incremental Learning-Based LLM**
3.  **Appropriate Waypoint Selection**
4.  **Circle-based Neighboring Waypoint Connection**

## 📊 Performance

Comprehensive evaluations were conducted using a set of synthetic maps and widely-adopted benchmarking maps related to 6 scenarios. compared with traditional, learning-based, and SOTA LLM-Enhanced baselines:

* **Speed:** Achieved **28.46 – 1050× speedup** compared with most baselines.
* **Memory:** Achieved **1.18 – 14.92× memory cost reduction**.
* **No Pre-training:** Compared with baselines requiring pre-training, iLLM-A* achieves an **8.47× memory reduction** without the need for pre-training.
* **Robustness:** Extensive evaluations using different LLMs show similar superior performance.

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






