<!DOCTYPE html>
<html>
<body>

<h1>GunnsBasicSocket</h1>
<img src="gunnshow/docs/shapes/GunnsBasicSocket.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link works in conjunction with [[GunnsBasicJumper]]s.
It extends [[GunnsBasicConductor]] with the ability to control
the jumpers' access to a node. A socket link allows one jumper <i>plug</i> (one end of a jumper link) to
attach that port of the jumper to the control node. A socket that already has a jumper plug connected
does not allow other jumper plugs to connect until the first plug has disconnected. When a plug
disconnects, that port of the jumper moves to the socket's ambient node.</p>
<p>See [[GunnsFluidSocket]] for more information. The GunnsBasicSocket is
the version used for electrical or thermal networks.  An example of the electrical analogy of a socket is an
electrical wall outlet - it controls access of an electrical plug (on the end of a cable -- see 
[[GunnsBasicJumper]]) to a building's power circuit.  When you
unplug the plug from the socket and hold it in your hand, it is electrically isolated from any other
part of the circuit (in GUNNS it might connect to Ground but be "self-sealing" so it doesn't flow).
You can then plug it into another socket, etc.</p>
<p>The socket itself is a link between the node it controls access of the plug to, and and ambient
node (which would usually be Ground in the electrical sense).  If the socket is given a conductivity,
this creates an electrical short between the circuit and Ground, as if there were frayed insulation,
etc.  This is analogous to a leaky fluid socket that can't make a good seal when connected and leaks
fluid to the ambient node.</p>
<p>Sockets can either be self-sealing or not.  Self-sealing means that when there's no jumper plug
connected, the link is closed and can't flow (electrically insulated or open-circuit).  Not
self-sealing means that when there's no jumper plug connected, the link is open to flow between the
two nodes.  Most electrical socket/jumper applications will be self-sealing, but the option is there
just in case.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The basic socket link can be connected to nodes in the same ways that a
[[GunnsFluidSocket]] can.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductivity</b> Same as [[GunnsBasicConductor]].
        This only governs the flow between the control node and the ambient node when the socket is
        not self-sealing and there is no jumper connected.</li>
        <li><b>selfSealing</b> (default = false): True means the socket is self-sealing (see the description above).
        Most electrical applications will be self-sealing when disconnected (open circuit).</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false):  Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)):  Same as [[GunnsBasicConductor]].</li>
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
