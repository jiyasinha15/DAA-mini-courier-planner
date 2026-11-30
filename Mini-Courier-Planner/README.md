# Mini-Courier Planner
## DAA Capstone Assignment | ETCCDA302

## 1. Project Overview
Mini-Courier Planner is a Python-based courier planning prototype that integrates sorting, dynamic programming, graph algorithms, and approximation techniques to simulate parcel selection and delivery route planning.

The system prioritizes parcels, selects parcels according to vehicle capacity, calculates shortest paths between delivery locations, and generates an approximate delivery route.

## 2. Problem Definition
A courier service needs to deliver multiple parcels to different destinations. The vehicle has a limited carrying capacity. The system must prioritize parcels, select an appropriate combination of parcels without exceeding capacity, and plan a route that visits the selected delivery destinations efficiently.

The problem is addressed by combining sorting, dynamic programming, shortest-path computation, and approximate Traveling Salesman Problem (TSP) route planning.

## 3. Objectives
- Prioritize parcels according to priority and deadline.
- Select parcels maximizing total value within the vehicle capacity.
- Represent the delivery network as a weighted graph.
- Calculate shortest paths between delivery locations.
- Generate an approximate delivery route.
- Measure and compare algorithm execution time.

## 4. Data Design

### Parcel Data
Each parcel contains the following attributes:

| Attribute | Description |
|---|---|
| ID | Unique parcel identifier |
| Destination | Delivery location |
| Priority | Parcel priority |
| Deadline | Delivery deadline |
| Weight | Parcel weight in kg |
| Value | Parcel value used for optimization |

Parcel data is stored in `data/parcels.csv`.

### Graph Data
The delivery network is represented using a weighted undirected graph.

- Vertices represent delivery locations.
- Edges represent roads connecting locations.
- Edge weights represent road distances.
- Depot represents the starting and ending location.

The graph data is stored in `data/graph.json`.

### Vehicle Capacity
The vehicle has a limited carrying capacity. The user can enter the capacity when running the application. The default capacity is 15 kg.

## 5. Algorithm Selection and Justification

### Merge Sort
Merge Sort is used to prioritize parcels according to descending priority and then ascending deadline. It provides O(n log n) time complexity.

### 0/1 Knapsack using Dynamic Programming
The Knapsack algorithm selects a combination of parcels that maximizes total value while respecting the vehicle's weight capacity. Each parcel can be selected at most once.

### Dijkstra's Algorithm
Dijkstra's algorithm calculates shortest distances from a source location to other locations in a weighted graph with non-negative edge weights.

### Nearest Neighbor TSP Approximation
Nearest Neighbor selects the closest unvisited delivery destination at each step and eventually returns to the depot. It provides an approximate delivery tour and does not guarantee the globally optimal TSP route.

## 6. System Workflow

1. Load parcel data from CSV.
2. Load the delivery graph from JSON.
3. Sort parcels according to priority and deadline.
4. Apply 0/1 Knapsack Dynamic Programming.
5. Select parcels according to vehicle capacity.
6. Calculate shortest-path distances using Dijkstra's algorithm.
7. Generate an approximate delivery tour using Nearest Neighbor.
8. Display the packing plan, route and runtime.
9. Save planning results in JSON format.

## 7. System Architecture

The application consists of the following modules:

- `main.py`: Entry point of the application.
- `courier_planner.py`: Integrates the data loading, parcel selection, graph processing and route planning.
- `algorithms.py`: Contains the sorting, Knapsack, Dijkstra, route approximation and benchmarking algorithms.
- `performance.py`: Performs runtime testing and generates performance results.
- `data/parcels.csv`: Sample parcel dataset.
- `data/graph.json`: Delivery network dataset.
- `outputs/`: Stores generated results and performance evidence.

## 8. Complexity Analysis

| Algorithm | Time Complexity |
|---|---|
| Merge Sort | O(n log n) |
| 0/1 Knapsack DP | O(nW) |
| Dijkstra using scan-based implementation | O(V² + E) |
| Nearest Neighbor route selection | O(k²) |

Where:
- n = number of parcels
- W = vehicle capacity
- V = number of graph vertices
- E = number of graph edges
- k = number of selected delivery destinations

## 9. Limitations
- The delivery dataset is illustrative.
- Nearest Neighbor generates an approximate route.
- The current system is a command-line prototype.
- Performance results depend on the input size and execution environment.

## 10. Future Scope
- Implement heap-based Dijkstra for improved graph performance.
- Compare multiple route optimization heuristics.
- Add a graphical user interface.
- Use larger delivery datasets.
- Introduce additional delivery constraints.

## 11. Conclusion
The Mini-Courier Planner integrates multiple Design and Analysis of Algorithms concepts into a single application. It uses sorting to prioritize parcels, Dynamic Programming to optimize packing, Dijkstra's algorithm to calculate shortest paths, and Nearest Neighbor to construct an approximate delivery route. The project demonstrates how algorithmic techniques can be combined to solve a practical courier planning problem.


## 12. Phase 2: Package Prioritization and Box Filling

### Parcel Prioritization
The parcels are sorted using Merge Sort according to descending priority and ascending deadline. This helps prioritize parcels for delivery.

### 0/1 Knapsack Optimization
Dynamic Programming is used to select the parcel combination that maximizes total value without exceeding the vehicle capacity. Each parcel can be selected at most once.

### Test Result
- Vehicle capacity: 15 kg
- Selected parcels: P05, P01, P07
- Total packed weight: 15 kg
- Total selected parcel value: 320

### DP Table
The program generates a Dynamic Programming table for different parcel combinations and weight capacities. Each cell represents the maximum achievable value for the corresponding number of parcels and capacity.

### Evidence
The terminal output displays the prioritized parcel list, selected parcels, total weight, total value, and the DP table.

## 13. Phase 3: Route Maker and Graph Processing

### Graph Representation
The delivery network is represented using a weighted undirected graph stored in JSON format. Vertices represent locations and edges represent roads with distance weights.

### Dijkstra's Algorithm
Dijkstra's algorithm is used to calculate shortest-path distances between delivery locations. A predecessor map is used to reconstruct the individual shortest paths.

### Nearest Neighbor TSP Approximation
The Nearest Neighbor heuristic chooses the closest unvisited destination based on shortest-path distances and returns to the depot. It generates an approximate delivery tour.

### Test Result
- Starting location: Depot
- Delivery destinations: Library, MainGate and SportsComplex
- Approximate delivery route: Depot → Library → MainGate → SportsComplex → Depot
- Total route distance: 27 distance units

### Evidence
The terminal output displays individual shortest paths, the approximate visit order and the total route distance.


## 14. Phase 4: Performance Testing and Optimization

### Performance Testing
Merge Sort was tested using multiple input sizes: 50, 100, 200 and 400 parcels. The benchmark measures the average execution time over repeated runs.

### Performance Evidence
- Runtime results are saved in `outputs/runtime_results.csv`.
- Runtime visualization is saved in `outputs/runtime_chart.png`.
- The benchmark uses multiple input sizes to observe how execution time changes.

### Optimization Analysis
Merge Sort has O(n log n) time complexity. It divides the input into smaller subproblems, sorts them recursively and merges the results.

Testing with larger input sizes helps observe its scalability. Future improvements include benchmarking additional algorithms, optimizing graph processing using a heap-based Dijkstra implementation and testing larger datasets.

### Evidence
The project generates a CSV file containing benchmark timings and a runtime chart showing Merge Sort performance across different input sizes.