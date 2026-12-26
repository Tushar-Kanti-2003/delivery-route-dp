# Pickup and Delivery Route Planner

Finds the shortest round trip that starts at home, completes up to 14 orders and returns home. Every pickup must come before its drop, and the bag has a fixed capacity. If several routes tie for shortest, all of them are printed in lexicographic order.

Individual project at IIT Delhi.

## Approach

- Each order is in one of three states: not picked, in the bag, or delivered. All orders are packed into one base-3 number.
- The answer for each (state, current stop) pair is computed once and saved.
- A second pass follows only the moves that can still finish at the shortest distance, which gives every tied route.
- Distances are compared with a 1e-9 tolerance so rounding does not hide a tie.

**Time:** O(n² · 3ⁿ). **Space:** O(n · 3ⁿ). With bag capacity 4, n = 14 takes about 64 seconds.

## Run

```
python3 src.py example.txt
```

Input format: the first line is `n C`, the second is the home position, then one line per order with `pickup_x pickup_y drop_x drop_y`.

`example.txt`:

```
2 1
0 0
1 0 2 0
-1 0 -2 0
```

Output:

```
Number of Optimal Routes: 2
Route 1: H -> P1 -> D1 -> P2 -> D2 -> H
Route 2: H -> P2 -> D2 -> P1 -> D1 -> H
Total Distance: 8.00
```
