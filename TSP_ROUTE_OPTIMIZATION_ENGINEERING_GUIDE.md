# AtmoSync — TSP Route Optimization Engineering Guide

## Purpose and separation of concerns

The Route Optimization Lab is an experimental multi-stop delivery planning module.
It complements the existing single-shipment arbitrage engine.
Arbitrage compares expected financial returns across alternative markets.
TSP determines a minimum-distance visiting sequence for selected locations.
The current TSP objective is distance, not profit or product quality.

## Graph representation

- The depot is represented by vertex index 0.
- Each selected market is represented by another vertex.
- The graph is complete because every pair of selected locations receives a distance.
- The graph is weighted because each edge has a geographic distance.
- The distance function is symmetric for the current geographic model.
- A valid closed tour starts at the depot and returns to it.
- Every selected market must be visited exactly once.

## Input constraints

The optimizer accepts between 2 and 10 total locations including the depot.
A selection with one depot and one market is valid.
The application requests at least one market before calculating a tour.
The location dataset supplies latitude and longitude for each point.
The selected market ordering determines the comparison baseline.
The baseline is not necessarily an actual previously dispatched route.

## Geographic distance model

The implementation uses the Haversine formula.
Latitude and longitude are converted from degrees to radians.
The intermediate Haversine value is clamped to the interval [0, 1].
The configured Earth radius in the implementation is 6371 kilometres.
The calculated edge weight represents great-circle distance.
It is not a road-network distance or a traffic-aware travel estimate.
The TSP module does not apply the road factor used by other project calculations.

## Algorithm: Held–Karp dynamic programming

Let S denote a subset of non-depot vertices.
Let j denote the final vertex of a partial route.
Define DP[S, j] as the minimum distance from the depot through S ending at j.
The implementation represents S as an integer bitmask.
A set bit indicates that the corresponding market belongs to S.
The depot bit is excluded from the subset of markets.

### Initialization

For each market j, initialize DP[{j}, j] to distance(0, j).
Store the depot as the predecessor of each single-market state.
These base cases represent direct trips from the depot.

### Transition

For each subset size from 2 to the number of markets:

1. Enumerate market subsets of that size.
2. Convert each subset into a bitmask.
3. For every possible endpoint j, remove j from the subset.
4. Evaluate all possible previous endpoints i in the reduced subset.
5. Add the edge cost from i to j to the earlier optimal state.
6. Store the minimum resulting cost and its predecessor.

The recurrence is:

`DP[S,j] = min(DP[S minus {j},i] + distance(i,j))`

The minimization ranges over all i in S except j.

### Closing the tour

Evaluate every possible final market in the complete market subset.
Add the distance from that final market back to the depot.
Choose the minimum total cost.
Follow stored predecessor indices to reconstruct the route.
Reverse the reconstructed market sequence and surround it with depot index 0.

## Complexity

- Time complexity: O(n^2 * 2^n).
- Space complexity: O(n * 2^n).
- The exponential growth motivates the ten-location input limit.
- Held–Karp finds an exact optimum for the supplied distance matrix.
- Exactness does not imply an optimal real-world road route.

## Visualization and metrics

The lab creates an SVG geographic schematic without external map services.
Longitude and latitude are scaled into display coordinates.
The orange dashed line represents the input-order closed tour.
The teal line represents the optimized closed tour.
The yellow node identifies the depot.
Node numbers indicate the optimized visiting sequence.
The schematic is not intended for navigation or geospatial measurement.

The page reports input-order distance, optimal distance and distance reduction.
Distance reduction equals baseline distance minus optimized distance, floored at zero.
Percentage reduction divides the reduction by the baseline distance.
A zero-distance baseline is handled without division by zero.
Displayed savings depend on the selected input ordering.

## Operator verification checklist

- [ ] Select a depot and one market; inspect the return leg.
- [ ] Select several markets and calculate the closed tour.
- [ ] Confirm that every selected market occurs once between depot entries.
- [ ] Confirm that the optimized distance is no greater than the baseline within numerical tolerance.
- [ ] Change the market selection and inspect recalculated metrics.
- [ ] Clear all selected markets and confirm the informational message.
- [ ] Compare the optimizer against exhaustive enumeration for a small instance.
- [ ] Check that the optimizer rejects inputs outside the supported location count.

## Limitations and extension opportunities

The current implementation does not model real traffic or road closures.
It does not account for vehicle capacity or multiple vehicles.
It does not enforce delivery time windows or service durations.
It does not model changing cargo deterioration along each route leg.
It does not optimize market revenue jointly with tour distance.
A future constrained vehicle-routing model could incorporate these factors.
Such extensions would require new objectives, data and validation tests.

## Repository references

- `analytics/tsp.py`: distance function, tour length and exact optimizer.
- `app/views/network.py`: location selection, route metrics and SVG rendering.
- `data/sample/locations.csv`: geographic input data.
- `tests/test_tsp.py`: automated optimizer checks.
- `UI_UPGRADE.md`: control-center upgrade notes.

This guide describes the implemented algorithm and provides proposed verification steps. It does not claim that a new test run or live road-network evaluation was performed.
