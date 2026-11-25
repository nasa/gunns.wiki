!gunnshow/docs/shapes/GunnsFluidNode.png!

## Background

Nodes are points in the circuit at which GUNNS solves for the potential, and between which Links compute & transport flows.  Fluid nodes are nodes for Fluid networks, and the node potential is fluid pressure.

## How To Use In GunnsDraw

### Rules

* Same as [[Basic Nodes|GunnsDraw-Basic-Node]].

### Configuration Data Parameters:

None.

### Input Data Parameters:

* **initialFluidState** (default = 0, must not be 0): This is the name of the [[Fluid State|Fluid_Aspect_Course_4_2_2]] object that defines the initial fluid state in the node.  This initial value can be overridden by capacitive links attached to the node.  This initial value is still required to be entered (not 0), even if it will be overridden by an attached capacitive link.

## Common Problems

* N/A.

## References

* N/A


