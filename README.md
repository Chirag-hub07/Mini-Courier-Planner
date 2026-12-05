# Mini-Courier Planner
 
**Parcel prioritization, packing and route planning using Merge Sort, Dynamic Programming, Dijkstra and Nearest-Neighbor TSP**
 
Capstone Assignment — Design & Analysis of Algorithms (ETCCDA302)
K.R. Mangalam University, Gurugram, Haryana
 
| | |
|---|---|
| **Submitted by** | Chirag Virdi |
| **Roll No.** | 2501420017 |
| **Class** | B.Tech CSE (Data Science) Sec-A |
| **Date** | 05/12/2026 |
 
---
 
## Overview
 
A courier company has to decide every day which parcels go out first, which of them fit in the van, and in what order the customers should be visited. The Mini-Courier Planner answers these three questions in one Python program. It combines four algorithms from the course, and the output of each stage becomes the input of the next.
 
| Stage | Algorithm | Time complexity | Why it was chosen |
|---|---|---|---|
| Prioritize | Merge Sort | O(n log n) | Stable and equally fast in every case |
| Pack | 0/1 Knapsack (DP) | O(n x W) | The van has a weight limit; each parcel is taken whole or not at all |
| Distances | Dijkstra (min-heap) | O((V+E) log V) | Real shortest road distances; roads are non-negative |
| Route | Nearest-Neighbor TSP | O(k^2) | Exact TSP is too slow; a fast approximation is enough |
 
## Project structure
 
```
Mini-Courier-Planner/
├── data.py          # parcels and road map (adjacency list)
├── sorting.py       # Stage 1: Merge Sort by deadline
├── knapsack.py      # Stage 2: 0/1 Knapsack (2D and 1D DP)
├── graph.py         # Stage 3: Dijkstra and all-pairs distances
├── route.py         # Stage 4: Nearest-Neighbor TSP
├── main.py          # joins all four stages
├── performance.py   # correctness tests, timings and charts
├── results.txt      # runtime table
├── runtime_chart.png
├── comparison_chart.png
└── screenshots/     # screenshot of every stage
```
 
## Sample dataset
 
Six parcels, six nodes, nine roads, van capacity 15 kg, depot at node 0.
 
| ID | Weight (kg) | Value | Deadline (days) | Location |
|---|---|---|---|---|
| P1 | 5 | 60 | 2 | 1 |
| P2 | 3 | 40 | 1 | 2 |
| P3 | 4 | 50 | 3 | 3 |
| P4 | 6 | 70 | 2 | 4 |
| P5 | 2 | 30 | 4 | 5 |
| P6 | 7 | 80 | 5 | 3 |
 
Roads (two-way): 0-1 = 4, 0-2 = 2, 1-2 = 1, 1-3 = 5, 2-3 = 8, 2-4 = 10, 3-4 = 2, 3-5 = 6, 4-5 = 3.
 
## Results for the sample data
 
| Stage | Result |
|---|---|
| Sorted order | P2, P4, P1, P3, P5, P6 |
| Packing plan (15 kg) | P2, P4, P3, P5 with weight 15 kg and value 190 |
| Delivery route | 0 -> 2 -> 3 -> 4 -> 5 -> 0 |
| Route length | 2 + 6 + 2 + 3 + 13 = 26 |
| Actual road path | 0, 2, 1, 3, 4, 5, 4, 3, 1, 2, 0 |
 
![Output of main.py](screenshots/main.py.png)
 
## Performance
 
Five random datasets (10, 50, 100, 200 and 400 parcels, up to 500 graph nodes and capacity 800) were tested. Each stage was timed with `time.perf_counter()` and the fastest of three runs was kept. All times are in milliseconds.
 
| Parcels | Merge sort | Built-in sort | Knapsack 2D | Knapsack 1D | Dijkstra | TSP | Correct |
|---|---|---|---|---|---|---|---|
| 10 | 0.018 | 0.004 | 0.11 | 0.04 | 0.33 | 0.008 | Yes |
| 50 | 0.118 | 0.016 | 1.74 | 0.62 | 3.35 | 0.035 | Yes |
| 100 | 0.481 | 0.036 | 7.84 | 2.9 | 15.05 | 0.239 | Yes |
| 200 | 0.608 | 0.148 | 29.75 | 12.33 | 64.34 | 0.432 | Yes |
| 400 | 2.506 | 0.535 | 137.66 | 55.61 | 438.03 | 2.988 | Yes |
 
![Runtime of each stage](runtime_chart.png)
![Comparison of steps](comparison_chart.png)
 
**Correctness checks**
- The DP knapsack matched a brute-force search in all 5 random trials, and the 1D version gave the same value.
- Merge sort matched Python's `sorted()`, and the chosen parcels never exceeded the capacity.
- Every route started and ended at the depot and visited each delivery point exactly once.
 
## Limitations
 
- The knapsack maximizes value and ignores deadlines, so an urgent parcel such as P1 can be left out while P5 is taken.
- Nearest-Neighbor does not guarantee the shortest route.
- The program plans only one trip with one van.
 
Possible improvements: deadline-aware packing, 2-opt or Held-Karp for the route, and support for several vans.
 
## How to run
 
1. Install Python 3 and matplotlib:
```
py -m pip install matplotlib
```
2. Run the planner:
```
py main.py
```
3. Run the tests, timings and charts:
```
py performance.py
```
 
## Author
 
Chirag Virdi — [github.com/Chirag-hub07](https://github.com/Chirag-hub07)
 
