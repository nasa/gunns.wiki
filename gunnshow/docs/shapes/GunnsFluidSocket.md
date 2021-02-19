<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSocket</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSocket.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link works in conjunction with [[GunnsFluidJumper]]s.
It extends [[GunnsFluidConductor]] with the ability to control
the jumpers' access to a node. A socket link allows one jumper <i>plug</i> (one end of a jumper link) to
attach that port of the jumper to the control node. A socket that already has a jumper plug connected
does not allow other jumper plugs to connect until the first plug has disconnected. When a plug
disconnects, that port of the jumper moves to the socket's ambient node.</p>
<p>To help you visualize this, imagine your car is in the garage and it has a flat tire.  There is
an air compressor with an attached hose.  You want to connect the loose end of the air compressor's
hose to the valve stem on the tire so you can fill the tire up.  The valve stem is our socket --
it controls access of the hose to the inside of the tire.  When you connect the end of the hose (the plug) to the valve stem (socket),
the hose (jumper) is connected to the insides of the tire (control node).  After you've filled up the
tire, you disconnect the hose from the tire.  The loose end of the hose is now open to the garage, and
the garage in this case is the socket's ambient node.  So the hose is now really connected to the
garage node.  Furthermore, the socket itself is also a link between
its control node (inside of the tire) and its ambient node (garage) so that it can leak between them
(maybe that's how the tire went flat in the first place!)</p>
<p>Sockets can either be self-sealing or not.  Self-sealing means that when there's no jumper plug
connected, the link is closed and can't flow (the way a tire valve stem is supposed to work -- it
holds the air inside the tire when there's no hose attached).  Not self-sealing means that when there's
no jumper plug connected, the link is open to flow between the two nodes.  An example of a non
self-sealing socket is a fire hydrant.  When the fire department takes the cap off it gushes water
into the street. That opening in the hydrant is a socket between the water main (control node) and
the outside (ambient node). When they hook up a fire hose to the socket, the socket seals so that it
doesn't flow between the water main and outside, and the jumper (hose) link takes over to flow from
the water main into your burning house (maybe that air compressor overheated).</p>
<p>Whether or not the socket is self-sealing, it can also leak between the control node and the ambient
node.  This would simulate a bad seal between the jumper plug and the control node.  This is controlled
with a leak-thru malfunction in the socket link.</p>
<p><i>Historical perspective: sockets & jumpers fulfill the same function as Config Valves from legacy
SSTF's PFN.</i></p>
<p>Like the fluid conductor, this link models gas isentropic expansion, but does not model any other
thermal effects and does not modify the mixture of the fluid passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This picture shows the various ways sockets can be connected to nodes, and one way they can't.
The first example is the most typical application we use - this socket controls access of one
jumper at a time to Node 0, and its ambient Node 1 is the surrounding room/cabin/etc.  The second
example shows how the ambient node can be Ground (pure vacuum) which we can use a lot in space
applications.  Putting both ports on Ground is a good way to store spare links.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidSocketConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b> (default = 0.0 m2, must be >= 0 and in general you should limit non-zero values
        to be between 1.0E-15 and 1.0E+15): Same as [[GunnsFluidConductor]].
        This only governs the flow between the control node and the ambient node when the socket is
        not self-sealing and there is no jumper connected.</li>
        <li><b>expansionScaleFactor</b> (default = 0.0, must be (0-1)): Same as [[GunnsFluidConductor]].</li>
        <li><b>selfSealing</b> (default = false): True means the socket is self-sealing (see the description above).</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false):  Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)):  Same as [[GunnsFluidConductor]].</li>
        <li><b>malfLeakRateFlag</b> (default = false):  Initial state of the leak-thru malfunction activation flag.
        This controls the leak rate between the control and ambient nodes.
        The leak applies when there is a jumper connected (self-sealing or not) and also when there is no
        jumper connected and the socket is self-sealing.</li>
        <li><b>malfLeakRateValue</b> (default = 0.0 (kg/s)): The initial flow rate of the leak-thru malfunction.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li>N/A</li>
        </ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li>N/A</li>
        </ul>
</p>


</body>
</html>
