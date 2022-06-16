This page describes the **Interfaces Method** for creating and maintaining super-network drawings.  [Refer here for a refresher and background on super-networks, the drawings, and the other method for using them.](Super-Network-Drawings-with-GunnsDraw)

## Workflow

This is the process for using the Interfaces Method.  We'll detail these more below:

1. Add Sub-Network Interface objects (from the GUNNS_Super.xml shape library) to your sub-network drawings and configure them.
2. Define the Key attribute for every node shape in the Sub-Network Interfaces.
3. Save and _netexport.py_ the sub-network drawings.  This is a crucial step because the netexport.py script generates and stores information about the interfaces in the drawing, for use by the _supcreate.py_ and _supexport.py_ scripts.
4. Create the super-network drawing using the _supcreate.py_ script, like normal.
5. In the super-network drawing, connect compatible Sub-Network Interfaces between sub-networks with the Sub-Network Interface Connection lines (from the GUNNS_Super.xml shape library).
6. Run the supexport.py script, like normal.

## Configure interfaces in your sub-networks

Whereas the [Super-Ports Method](Super-Network-Drawings-with-GunnsDraw#super-ports-method) allows you to use a sub-network drawing as-is without any pre-conditions, this Interfaces Method requires you to first add **Sub-Network Interfaces** to the sub-network drawings that you want to connect.

A **Sub-Network Interface** is just a container of node shapes in your sub-network.  It defines a set of nodes that are paired with their counterparts in a Sub-Network Interface in another sub-network.  The nodes are paired by defining a **'Key'** attribute that matches between each set of nodes.

To illustrate, the connections made between these two sub-networks, using the Interfaces Method and Super-Port Method, are equivalent.  In both methods, Port 1 of link_2 in SubNetwork_B is overridden to connect to Node 1 in SubNetwork_A:

![default](images/GunnsDraw_Wiki_Super_Methods.png)

Some details about setting up these Sub-Network Interfaces:

* You can have any number of Sub-Network Interfaces in a sub-network.
* Each Sub-Network Interface must have a unique name in its sub-network.  These names are what you see in the super-network drawing, so we recommend using descriptive names for the things they interface.  These names are not C/C++ variables, so they can have spaces in them, etc.
* A Sub-Network Interface can contain normal numbered nodes, reference nodes, or ground nodes.
* A Sub-Network Interface can contain 1 or more nodes.
* The Sub-Network Interface shape is found in the gunns/draw/libraries/GUNNS_Super.xml shape library.  Drag it into your network, change its name, and move nodes into it.
* It's your preference as to whether to open or collapse the Sub-Network Interface container.  We recommend leaving them open in your sub-network drawing, so you can see which links connect to which nodes in it, and leave it collapsed in the super-network drawing.
* Every node shape within the Sub-Network Interfaces requires a shape data attribute called **Key**.
  * The node shapes do not have this by default, so you must either add them manually, or let the _netexport.py_ script add them.
  * To add the Key attribute manually, right-click on the node shape and select Edit Data.  In the pop-up data editing window, enter Key in the "Enter Property Name" field and click the Add Property button, then enter your desired value for the Key property.
  * The Key value can be any string you like -- it doesn't become a C/C++ variable so it can have spaces, etc.
  * The _netexport.py_ script will add a Key attribute to any such nodes that are missing it.
    * It will give the Key a default value.
    * You will need to reopen the drawing and change the default Key values assigned by _netexport.py_ so that they will match the Keys in the connected Sub-Network Interfaces in other networks. 
    * Because this is more effort, it's better to add the Keys manually when you first create the Sub-Network Interfaces.
  * The Key data should look something like below in the data edit window:

![default](images/GunnsDraw_Wiki_Interfaces_Edit_Data.png)

## Sub-Network Interface Connections and Compatibility

In the super-network drawing, you connect Sub-Network Interfaces together with the Sub-Network Interface Connection lines.  However, if the connected interfaces are not compatible, the _supexport.py_ script will abort with an error.  For connected interfaces to be compatible:

* Each interface must have the same number of node shapes.
* All nodes must have Key attributes.
* The set of Key attributes must match, i.e. the set of Keys in one interface must match the set of Keys in the other interface.
* For each Key value in the connected interfaces, there should be exactly 1 numbered node, and the rest must be Ground nodes.
* You can connect more than 2 interfaces together, provided the above rules are met.
* Whereas the node Keys must match between all connected interfaces, the interface container names do not have to match.
* Note that you cannot use both Super-Port connections and Sub-Network Interface connections in the same super-network drawing.  This would be  trying to use both the Super-Ports Method and Interface Method, which would defeat the purpose of using the Interface Method.  The _supexport.py_ script will error out if you try to use both in the same super-network drawing.

This illustrates an example of 3 interfaces connected together.  We show the example Key values, but they would actually be attributes of the node shapes, as described above:

![default](images/GunnsDraw_Wiki_Interfaces_Connection.png)

## How connections work

Every link port that connects to a Ground node in a Sub-Network Interface is overridden, in the super-network configuration Python file exported by _supexport.py_, to connect to the numbered node with the same Key value in the connected interface.  Refer to the first drawing above.  Since port 1 of link_2 in SubNetwork_B connects to an interface Ground node, it ends up connected to the numbered node (1) in the connected interface in SubNetwork_A.  The shared Key value of the interface nodes determines which interfaces nodes, and therefore the link ports connected to them, become connected.  A link port that connects to a numbered node in an interface is not actually moved - instead, the links that connect to the Ground interface nodes with the same key are moved to its numbered node.

## Modify & Export a Super-Network: supexport.py

You run _supexport.py_ just the same way as you do with the [Super-Ports Method (see here for a review).](Super-Network-Drawings-with-GunnsDraw#modify--export-a-super-network-supexportpy)

The -u PROJECT_PATH option works with the Interfaces Method, however you must remember to always _netexport.py_ your sub-network drawing changes before you run supexport.py to update the super-network drawing.
