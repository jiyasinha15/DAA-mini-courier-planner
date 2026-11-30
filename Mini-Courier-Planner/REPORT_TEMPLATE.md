# Mini-Courier Planner — Capstone Report

**Course:** Design & Analysis of Algorithms (ETCCDA302)  
**Institution:** K.R. Mangalam University, Gurugram  
**Student:** ____________________  
**Roll Number:** ____________________  
**Faculty:** Dr. Shweta Agarwal  

## 1. Problem definition
The project accepts a list of parcels and a weighted delivery-location graph. It prioritizes parcels, chooses a high-value set within vehicle capacity, and creates an approximate delivery tour.

## 2. Data design
Describe the parcel fields (`id`, `destination`, `priority`, `deadline`, `weight`, `value`) and the graph representation (vertices and weighted undirected edges).

## 3. Algorithm selection and justification
- Merge Sort for predictable O(n log n) prioritization.
- 0/1 Knapsack DP for capacity-constrained parcel selection.
- Dijkstra for shortest paths on a non-negative weighted graph.
- Nearest Neighbor for a practical TSP approximation.

## 4. Integrated workflow
1. Load CSV and JSON datasets.
2. Sort parcels by priority and deadline.
3. Run 0/1 Knapsack for the selected capacity.
4. Compute shortest-path distances using Dijkstra.
5. Apply Nearest Neighbor to visit selected destinations and return to depot.
6. Save results and measure runtime.

## 5. Test cases
Record the capacity, selected parcels, packed weight, packed value, route, and route distance for each run.

| Test | Capacity | Expected check | Actual result |
|---|---:|---|---|
| 1 | 0 | No parcel selected | |
| 2 | 5 | Packed weight does not exceed 5 | |
| 3 | 15 | Packed weight does not exceed 15 | |
| 4 | 25 | Packed weight does not exceed 25 | |

## 6. Performance analysis
Insert `outputs/runtime_chart.png` and discuss the observed runtime. Report actual measurements from your own computer; do not invent values.

## 7. Complexity analysis
Include the complexity table from README.md and explain the variables used.

## 8. Results and limitations
Discuss the sample result, the approximate nature of Nearest Neighbor, and any limitations of the prototype.

## 9. Future enhancements
Possible extensions include a priority-aware optimization objective, larger real datasets, a heap-based Dijkstra implementation, and comparison with other TSP heuristics.

## 10. Screenshots
Insert screenshots of the actual program execution, benchmark CSV/chart, and project folder.

## 11. Conclusion
Summarize how sorting, dynamic programming, graph algorithms, approximation, and runtime analysis were integrated.
