# Binary Star System Simulation

A pure-Python numerical simulation that calculates and plots the 2D orbital trajectories and barycenter (center of mass) motion of a binary star system under Newtonian gravity.

## Features
* **Two-Body Dynamics:** Computes mutual gravitational attraction and individual accelerations at each time step ($G = 1$ normalized units).
* **Barycenter Tracking:** Plots the path of the system's center of mass alongside both stars.
* **Collision Safeguard:** Automatically halts integration if the separation distance drops below $r < 0.1$ to prevent numerical singularities.
* **Zero Heavy Dependencies:** Built using only Python's standard `math` module and `matplotlib`.

## Sample Output
![Binary Star Orbits]("C:\Users\Dell\Desktop\ta5x\orbits-spirals.jpeg")

## How to Run
1. Make sure you have Python and `matplotlib` installed:
   ```bash
   pip install matplotlib
   ```
2. Run the script:
   ```bash
   python binary_stars.py
   ```
3. Enter your initial conditions when prompted.

### Example Initial Values (Stable Elliptical Orbit)
If you want to test a bound binary orbit right away, try entering these values:

![Sample Value For The Above Mentioned Output]("C:\Users\Dell\Desktop\ta5x\spiral_orbit_data.jpeg")
| **Initial $v_y$** | `-1.1` | `1.1` |

