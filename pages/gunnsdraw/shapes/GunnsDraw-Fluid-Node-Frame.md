!gunnshow/docs/shapes/GunnsFluidNodeFrame.png!

## Background

This is identical in function to a [[Fluid Node|GunnsDraw-Fluid-Node]], just with a different graphical shape.  We commonly use these for nodes that represent large volumes, such as a vehicle cabin.

## How To Use In GunnsDraw

The rectangular frame shape can be resized to fit other objects inside of it.  Objects shown inside of the frame in the drawing are not actually contained in the node object, but are conceptually inside the volume that the frame represents.  See _gunns/sims/networks/example_space_vehicle/ExampleCabinFluid.xml_ for an example.  The frame node is node number 0 (denoted at the top left of the frame).  Note how there are many cabin equipment objects inside the frame, such as the _cabinFan_, _airVents_, and nodes 1-4.  These are separate objects in the network not associated with node 0.  Note how links _airVents_, _crew_, and _scrubbers_ connect to the thick frame border for node 0 - this is how you connect links to the frame node.  The air flow loop between the _scrubbers_ and _airVents_ links creates a loop flowing from node 0, through nodes 1-4, and back to 0 again.

### Rules

* Same as [[Basic Nodes|GunnsDraw-Basic-Node]].

### Configuration Data Parameters:

None.

### Input Data Parameters:

* **initialFluidState** (default = 0, must not be 0): Same as [[Fluid Node|GunnsDraw-Fluid-Node]].

## Common Problems

* N/A.

## References

* N/A


