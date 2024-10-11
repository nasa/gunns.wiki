<!DOCTYPE html>
<html>
<body>

<h1>GunnsBasicCapacitor</h1>
<img src="gunnshow/docs/shapes/GunnsBasicCapacitor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models an electrical capacitor in GUNNS networks and its ability to store charge as
<i>capacitance</i>. This can be used to model RC circuits in GUNNS.  This link applies its
capacitance across the attached basic nodes.  Nodes with an attached capacitor or similar link are
called capacitive nodes; those that do not are called non-capacitive nodes.</p>
<p>In GUNNS, capacitance <i>C</i> is the change in quantity <i>Q</i> needed to cause a unit change in potential <i>P</i>.</p>
<p><b>NOTE:</b> this link is not designed to work in non-linear networks.  So although this link can be used in linear electrical and thermal networks, it <i>should not</i> be used in non-linear electrical networks.</p>
<h3><u>How To Use in GunnsDraw</u></h3>
<p>This picture shows the ways that basic capacitors can be connected to nodes.  Unlike the 
[[GunnsThermalCapacitor]] and 
[[GunnsFluidCapacitor]] links, which must connect their Port 1
to ground, the basic capacitor can connect between two non-Ground nodes.  Also, unlike the thermal
and fluid capacitors, you can put more than one basic capacitor on the same node.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsBasicCapacitorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Both ports cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>A "feature" of GUNNS is that any node or nodes that are isolated from any capacitance or
        voltage/current sources have their voltage solve to zero.  This is because non-capacitive
        nodes represent locations that have zero ability to store charge, when they are isolated
        their potential is undefined -- the GUNNS solver handles this ambiguity by setting it to zero,
        as if the point discharges instantantaneously to Ground.  To avoid a sensor detecting zero
        voltage in an isolated node, add some small non-zero capacitance to the node.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction activation flag.
        <font color="red">NOTE:</font> the blockage malfunction is deliberately not implemented in this link and has no
        effect.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage malfunction activation value.</li>
        <li><b>capacitance</b> (default = 0.0, must be >= 0): Initial capacitance of the 
        capacitor.  This is usually constant for most capacitors but is technically "input data" to
        allow for changing capacitance in a derived class modeling higher-order effects.  The units
        of capacitance are Farads, which is not a Trick-recognized unit.  In Trick-recognized units
        it is (amp*s/V).</li>
        <li><b>potential</b> (default = 0): This is the intial voltage that the Port 0 node is set
        to.  The link doesn't initialize the Port 1 node voltage.</li>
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
