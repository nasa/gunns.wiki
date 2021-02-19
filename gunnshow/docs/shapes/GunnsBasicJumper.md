<!DOCTYPE html>
<html>
<body>

<h1>GunnsBasicJumper</h1>
<img src="gunnshow/docs/shapes/GunnsBasicJumper.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link works in conjunction with [[GunnsBasicSocket]]s.
It extends [[GunnsBasicConductor]] with an optional <i>Jumper Plug</i>
object on either port that can connect to socket links.  See [[GunnsFluidJumper]] --
the basic jumper works the same way.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p><b>Socket Lists</b></p>
<p>To configure a jumper, first you need to create one or more <i>socket lists</i>.  See the discussion
on sockets lists in [[GunnsFluidJumper]] and follow the same
procedure.  Sockets lists work the same for basic sockets as for fluid sockets.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>None.  Unlike most other conductors, this link can connect both ports to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductivity</b>: Same as [[GunnsBasicConductor]].
        This conductivity governs flow through the link when both ends either don't have a plug and are permanently attached to a node,
        have a plug that is connected to a socket, or have a plug that isn't connected to a socket and is
        not self-sealing.</li>
        <li><b>plug0</b>: Same as [[GunnsFluidJumper]].</li>
        <li><b>plug1</b>: Same as [[GunnsFluidJumper]].</li>
        <li><b>selfSealing0</b>: Same as [[GunnsFluidJumper]].</li>
        <li><b>selfSealing1</b>: Same as [[GunnsFluidJumper]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>connection0</b>: Same as [[GunnsFluidJumper]].</li>
        <li><b>connection1</b>: Same as [[GunnsFluidJumper]].</li>
        <li><b>Jumper Plug 0 Type</b>: Same as [[GunnsFluidJumper]].</li>
        <li><b>Jumper Plug 1 Type</b>: Same as [[GunnsFluidJumper]].</li>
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
