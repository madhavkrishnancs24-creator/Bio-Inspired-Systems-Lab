# Bio Inspired Systems Lab (23CS5BSBIS)

**Madhav Krishnan Natarajan – 1WA24CS162**  
B.M.S. College of Engineering, Department of CSE (Sep 2026 – Jan 2027)

| No. | Program | Code |
|---|---|---|
| 1 | Genetic Algorithm – Optimal Car Body Panel Shape for Minimum Drag and Maximum Downforce | [program1_genetic_algorithm.py](program1_genetic_algorithm.py) |
| 2 | Particle Swarm Optimization – Solar Panel Placement and Orientation on a Rooftop | [program2_pso_solar_panels.py](program2_pso_solar_panels.py) |
| 3 | Ant Colony Optimization – Waste Collection Route Optimization | [program3_aco_waste_collection.py](program3_aco_waste_collection.py) |
| 4 | Cuckoo Search – Optimal Placement of EV Charging Stations | [program4_cuckoo_ev_charging.py](program4_cuckoo_ev_charging.py) |
| 5 | Grey Wolf Optimizer – Cloud Computing Task Scheduling | [program5_gwo_cloud_scheduling.py](program5_gwo_cloud_scheduling.py) |
| 6 | Parallel Cellular Algorithm – Crowd Evacuation through a Cluttered Room | [program6_pca_crowd_evacuation.py](program6_pca_crowd_evacuation.py) |
| 7 | Gene Expression Algorithm – Symbolic Regression for Discovering Non-linear Physical Laws | [program7_gea_symbolic_regression.py](program7_gea_symbolic_regression.py) |

Run any program with `python3 <file>.py` (Python 3, standard library only).

## Outputs

### Program 1: Genetic Algorithm – Optimal Car Body Panel Shape for Minimum Drag and Maximum Downforce

```
Madhav Krishnan Natarajan 1WA24CS162
Baseline Car A : [0.15, 12.5, 28.0, -0.05, 14.2] -> score 1.1651
----------------------------------------------------
Generation  1 has score 1.8767
Generation 10 has score 1.9791
Generation 20 has score 2.0215
Generation 30 has score 2.0263
Generation 40 has score 2.0273
Generation 50 has score 2.0279
----------------------------------------------------
Optimal bumper height   : 0.109 meters
Optimal hood angle      : 11.40 degrees
Optimal windshield tilt : 25.41 degrees
Optimal roof taper      : -0.05 meters
Optimal rear wing angle : 4.89 degrees
Drag = 707.1 N, Downforce = 1433.9 N, Volume = 1.200 m^3
Ultimate Efficiency     : 2.0279
```

### Program 2: Particle Swarm Optimization – Solar Panel Placement and Orientation on a Rooftop

```
Madhav Krishnan Natarajan 1WA24CS162
Roof 20 m x 12 m | 5 panels of 1.7 m x 1.0 m | Pr = 400 W | H = 5 h/day
------------------------------------------------------------
Iteration   1 : Best fitness = -9.3846
Iteration  20 : Best fitness = -9.9127
Iteration  40 : Best fitness = -9.9771
Iteration  60 : Best fitness = -9.9990
Iteration  80 : Best fitness = -10.0000
Iteration 100 : Best fitness = -10.0000
------------------------------------------------------------
Best arrangement  (x, y, tilt, azimuth):
Panel 1 : x=  6.14  y=  6.25  tilt= 13.03  azimuth= 180.31
Panel 2 : x=  1.65  y=  7.01  tilt= 12.96  azimuth= 179.94
Panel 3 : x=  1.24  y= 11.50  tilt= 13.01  azimuth= 179.92
Panel 4 : x= 10.82  y= 11.40  tilt= 13.04  azimuth= 180.00
Panel 5 : x= 17.92  y=  3.07  tilt= 12.97  azimuth= 179.94
Total daily energy = 10.000 kWh   (penalty = 0.000)
Best fitness (iteration 100) = -10.000
```

### Program 3: Ant Colony Optimization – Waste Collection Route Optimization

```
Madhav Krishnan Natarajan 1WA24CS162
Collection points : A, B, C, D, E, F, G (A = depot)
Ants = 10, Iterations = 100, alpha = 1.0, beta = 2.0, rho = 0.5
--------------------------------------------------
Iteration   1 : best distance = 35 km | colony average = 42.2 km
Iteration   2 : best distance = 26 km | colony average = 32.2 km
Iteration   3 : best distance = 26 km | colony average = 27.8 km
Iteration  20 : best distance = 26 km | colony average = 26.0 km
Iteration  40 : best distance = 26 km | colony average = 26.0 km
Iteration  60 : best distance = 26 km | colony average = 26.0 km
Iteration  80 : best distance = 26 km | colony average = 26.0 km
Iteration 100 : best distance = 26 km | colony average = 26.0 km
--------------------------------------------------
Optimal Garbage Collection Route:
  A -> B -> C -> D -> E -> F -> G -> A
Leg distances (km): [3, 4, 3, 5, 4, 3, 4]
Iteration 100 : best distance = 26 km
```

### Program 4: Cuckoo Search – Optimal Placement of EV Charging Stations

```
Madhav Krishnan Natarajan 1WA24CS162
Nests = 25, Stations k = 3, Iterations = 100, Pa = 0.25, alpha = 0.5
--------------------------------------------------------
Initial nests : Best Fitness = 280.00
Iteration   1 : Best Fitness = 280.00
Iteration   2 : Best Fitness = 270.00
Iteration   3 : Best Fitness = 255.00
Iteration  20 : Best Fitness = 249.00
Iteration  40 : Best Fitness = 249.00
Iteration  60 : Best Fitness = 249.00
Iteration  80 : Best Fitness = 249.00
Iteration 100 : Best Fitness = 249.00
--------------------------------------------------------
Optimal Charging Station Locations : [4, 7, 9]
Minimum total weighted distance    : 249.00

EV users per location  (# = 5 users, S = charging station)
Loc  1   | ####           20
Loc  2   | #######        35
Loc  3   | ###            14
Loc  4 S | ##########     52
Loc  5   | ########       38
Loc  6   | #####          24
Loc  7 S | #############  67
Loc  8   | ######         30
Loc  9 S | ##########     52
Loc 10   | ###            13
```

### Program 5: Grey Wolf Optimizer – Cloud Computing Task Scheduling

```
Madhav Krishnan Natarajan 1WA24CS162
Tasks = 10, VMs = 4, Wolves = 30, Iterations = 200
----------------------------------------------------------
Iteration   1 : best fitness = 0.327872
Iteration  40 : best fitness = 0.315059
Iteration  80 : best fitness = 0.313037
Iteration 120 : best fitness = 0.313037
Iteration 160 : best fitness = 0.313037
Iteration 200 : best fitness = 0.313037
----------------------------------------------------------
Optimal task schedule:
  T1  -> VM4       T2  -> VM1
  T3  -> VM3       T4  -> VM2
  T5  -> VM3       T6  -> VM2
  T7  -> VM4       T8  -> VM2
  T9  -> VM4       T10 -> VM4
VM busy times (s): [10.0, 11.0, 10.67, 10.8]
Makespan           : 11.00 seconds
Energy Consumption : 5341.3 J
Load Imbalance (LB): 0.375 s
Best fitness       : 0.313037

Performance comparison
Method       |   Makespan |      Energy |       LB | F
Round Robin  |    25.00 s |    5671.3 J |  7.910 s | 0.4674
Random       |    27.33 s |    5350.7 J |  9.542 s | 0.4788
GWO          |    11.00 s |    5341.3 J |  0.375 s | 0.3130
```

### Program 6: Parallel Cellular Algorithm – Crowd Evacuation through a Cluttered Room

```
Madhav Krishnan Natarajan 1WA24CS162
Grid 5 x 5 | people = 4 | exit at (0, 4)
Initial grid:
   . . . . E
   . P . P .
   . . # . .
   P . . P .
   . . . . .
Step 1:  (evacuated so far = 1)
   . . P . E
   . . . . .
   . P # . P
   . . . . .
   . . . . .
Step 2:  (evacuated so far = 1)
   . . . P E
   . . P . P
   . . # . .
   . . . . .
   . . . . .
Step 3:  (evacuated so far = 2)
   . . . P E
   . . . P .
   . . # . .
   . . . . .
   . . . . .
Step 4:  (evacuated so far = 3)
   . . . . E
   . . . P .
   . . # . .
   . . . . .
   . . . . .
Step 5:  (evacuated so far = 4)
   . . . . E
   . . . . .
   . . # . .
   . . . . .
   . . . . .
All people evacuated!  Total steps taken = 5
```

### Program 7: Gene Expression Algorithm – Symbolic Regression for Discovering Non-linear Physical Laws

```
Madhav Krishnan Natarajan 1WA24CS162
Note example verification : ['*', '+', 'x', 'y', 'x', 'x', 'y']
                       -> ((y+x)*x)
Head h = 4, Tail t = 5, Chromosome length L = 9
------------------------------------------------------------
Gen   0 | Fitness: 0.090909 | Eqn: (y+(x*x))
Gen   6 | Fitness: 0.333333 | Eqn: (y+((x+y)*x))
Gen   8 | Fitness: 1.000000 | Eqn: ((x*x)+(y*x))
Law discovered!
------------------------------------------------------------
Best chromosome : ['+', '*', '*', 'x', 'x', 'y', 'x', 'x', 'y']
Discovered law  : z = ((x*x)+(y*x))
Final fitness   : 1.000000 (generation 8)
```
