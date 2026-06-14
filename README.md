# Disk Scheduling Algorithms Simulator

This project is a Python simulator for classic disk scheduling algorithms used in operating systems. It processes the same disk I/O request queue using different algorithms, records the service order, calculates the total seek distance, and visualizes disk arm movement.

## Project Values

The simulator uses these fixed values:

```python
queue = [98, 183, 37, 122, 14, 124, 65, 67]
start = 53
direction = "right"
total_cylinders = 200
```

The valid cylinder range is:

```text
0 to 199
```

## Algorithms Implemented

The simulator includes all required algorithms:

- FCFS: First-Come, First-Served
- SSTF: Shortest Seek Time First
- SCAN
- C-SCAN: Circular SCAN
- LOOK
- C-LOOK: Circular LOOK

It also includes one bonus algorithm:

- LIFO: Last-In, First-Out

## Features

- Runs all algorithms on the same request queue for fair comparison
- Calculates total head movement for each algorithm
- Records the order in which requests are served
- Handles duplicate requests independently
- Handles empty request queues
- Handles requests already at the current head position
- Validates the initial head position
- Validates the request queue values
- Validates the initial head direction
- Displays a movement graph for each algorithm
- Displays a bar chart comparing total seek distances

## Output

For each algorithm, the program prints:

- The service order
- The total seek distance

For SCAN and C-SCAN, the program also prints the movement path when it includes disk boundary movement, such as cylinder `0` or `199`.

Example:

```text
SCAN
Order: [65, 67, 98, 122, 124, 183, 37, 14]
Movement Path: [65, 67, 98, 122, 124, 183, 199, 37, 14]
Total Distance: 331
```

The order shows actual serviced requests. The movement path shows the full head movement used to calculate seek distance.

## Visualization

The program creates:

- A line chart for each algorithm showing disk arm movement over time
- A bar chart comparing total seek distances across all algorithms

## Requirements

Install Python and Matplotlib.

```bash
pip install matplotlib
```

## How to Run

Run the Python file:

```bash
python3 disk_scheduling_simulator.py
```

The results will be printed in the terminal, and the graphs will open automatically.

## Expected Result Summary

Using the fixed project values, the total seek distances are:

```text
FCFS:   640
SSTF:   236
SCAN:   331
C-SCAN: 382
LOOK:   299
C-LOOK: 322
LIFO:   609
```

For this request queue, SSTF gives the lowest total seek distance.

## Files

- `disk_scheduling_simulator.py`: Main Python implementation
- `README.md`: Project description and usage instructions

