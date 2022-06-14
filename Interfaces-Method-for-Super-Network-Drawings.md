This page describes the **Interfaces Method** for creating and maintaining super-network drawings.  [Refer here for a refresher and background on super-networks, the drawings, and the other method for using them.](Super-Network-Drawings-with-GunnsDraw)

## Set up interfaces in your sub-networks

Whereas the [Super-Ports Method](Super-Network-Drawings-with-GunnsDraw#super-ports-method) allows you to use a sub-network drawing as-is without any pre-conditions, this Interfaces Method requires you to first add **Sub-Network Interfaces** to the sub-network drawings that you want to connect.

A **Sub-Network Interface** is just a container of node shapes in your sub-network.  It defines a set of nodes that are paired with their counterparts in a Sub-Network Interface in another sub-network.  The nodes are paired by defining a **'Key'** attribute that matches between each set of nodes.

To illustrate, the connections made between these two sub-networks, using the Interfaces Method and Super-Port Method, are equivalent.  In both methods, Port 1 of link_2 in SubNetwork_B is overridden to connect to Node 1 in SubNetwork_A:

![default](images/GunnsDraw_Wiki_Super_Methods.png)
