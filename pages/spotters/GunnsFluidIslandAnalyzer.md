## Background

This spotter finds out useful information about the [[island|Islands]] that a given node in a fluid network belongs to.  An island is a group of nodes that are connected to each other through conductive paths, and have no conductive paths to the rest of the network.  You attach the spotter to a node, and after each network solution, it finds which nodes are in that node's island and analyzes their contents: total volume, mass and energy, which nodes have the highest and lowest pressure and temperature, and so on.  For example, finding the lowest pressure node in an island can sometimes be used for leak detection.

This spotter only works when the network solver is in an island-finding mode (`FIND` or `SOLVE`), because it uses the island that the solver finds for the attached node.  When the solver island mode is `OFF` (the default), the spotter doesn't get island information from the solver.  See [[Islands]] for how to set the solver island mode.

This spotter is for fluid networks.  For basic networks (electrical, thermal, etc.), use the `GunnsBasicIslandAnalyzer` spotter, which gives the island size, which nodes are in it, and the sum of the net flux of all nodes in the island.

The spotter outputs these terms, which you can view or send to other models.  These are all updated after every network solution:

* **mIslandSize** (--): The number of nodes in the attached node's island, including the attached node.
* **mIslandNodes** (--): An array of flags, one for each network node not including Ground, which are true for nodes in the island.
* **mIslandVolume** (m3): The total volume of all nodes in the island.
* **mIslandMass** (kg): The total fluid mass in all nodes in the island.
* **mIslandConstituentMass** (kg): An array of the total mass of each fluid constituent in the island, in the order of the network's fluid configuration.
* **mIslandEnergy** (J): The total fluid energy (mass * specific enthalpy) in all nodes in the island.
* **mHiPressure**, **mHiPressureNode** (kPa, --): The highest node pressure in the island, and the node that has it.
* **mLoPressure**, **mLoPressureNode** (kPa, --): The lowest node pressure in the island, and the node that has it.
* **mHiTemperature**, **mHiTemperatureNode** (K, --): The highest node temperature in the island, and the node that has it.
* **mLoTemperature**, **mLoTemperatureNode** (K, --): The lowest node temperature in the island, and the node that has it.
* **mHiMoleFraction**, **mHiMoleFractionNode** (--, --): Arrays of the highest mole fraction of each fluid constituent in the island, and the node that has it.
* **mLoMoleFraction**, **mLoMoleFractionNode** (--, --): Arrays of the lowest mole fraction of each fluid constituent in the island, and the node that has it.
* If the network has [[Trace Compounds|Trace_Compounds]]:
  * **mIslandTcMass** (kg): An array of the total mass of each trace compound in the island.
  * **mHiTcMoleFraction**, **mHiTcMoleFractionNode** (--, --): Arrays of the highest mole fraction of each trace compound in the island, and the node that has it.
  * **mLoTcMoleFraction**, **mLoTcMoleFractionNode** (--, --): Arrays of the lowest mole fraction of each trace compound in the island, and the node that has it.

When the spotter isn't attached to a valid node, or the solver hasn't found an island for it, the island size and totals are zero and the node numbers are -1.

You can change the attached node at any time during the run, by setting **mAttachedNode** from the Trick input file or the sim bus, or by calling the `setAttachedNode()` method.  The spotter analyzes the new node's island on the next pass.

## How To Use in GunnsDraw

You'll find this spotter, labeled _Fluid Island Analyzer_, in the _gunns/draw/libraries/GUNNS_Spotters.xml_ shape library.  This is a spotter, so doesn't have port connections to nodes or links in the drawing.  Rather, it is associated with the whole network's node list by its **ConstructorArgs** parameter, below.  It's a good idea to always include one of these spotters in your fluid networks, since it is handy for troubleshooting.

### ConstructorArgs Parameter:

This should be `netNodeList`, which is the network's node list.  The shape already defaults to this, so you shouldn't need to change it.

### Configuration Data Parameters:

This spotter has no configuration data.

### Input Data Parameters:

This spotter has no input data.  The attached node, **mAttachedNode**, isn't part of the input data.  It defaults to -1 (not attached), so you must set it from the Trick input file or the sim bus, or by calling `setAttachedNode()`, for the spotter to do anything.

## Common Problems

* **The spotter outputs are all zero:** Make sure the network solver is in an island-finding mode, such as `FIND` or `SOLVE`, and that **mAttachedNode** is set to a valid, non-Ground node number.  The spotter goes idle, without any error, if the attached node number is invalid.
* **The island has only 1 node:** The attached node has no conductive paths to any other node right now.  Source links (like [[GunnsFluidSource]]) and capacitance don't join nodes into the same island -- only conductive paths do.  See [[Islands]].

## References

* _gunns/core/GunnsFluidIslandAnalyzer.hh_
* [[Islands]]
