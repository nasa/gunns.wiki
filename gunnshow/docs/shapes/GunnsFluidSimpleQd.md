<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSimpleQd</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSimpleQd.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This is a simple Quick-Disconnected link.
It inherits [[GunnsFluidConductor]] and is
identical to [[GunnsFluidValve]] except that its position is tracked
as an CONNECTED/DISCONNECTED enumeration rather than the valve's (0-1) floating-point value, and it
lacks a leak-thru malfunction.
CONNECTED is equivalent to a valve position of 1, and DISCONNECTED is equivalent to a position of 0.</p>
<p>Like the valve, the simple QD models isentropic expansion and thermal convection effects, but does
not modify the mixture of the fluid passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The GunnsFluidSimpleQd can be hooked up to nodes in exactly the same way that regular fluid conductors can.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>state</b> (default = GunnsFluidSimpleQd::DISCONNECTED): Initial QD connection state.
                <ul>
                <li>CONNECTED is fully open (effective conductivity = <b>maxConductivity</b>),
                and DISCONNECTED is fully closed (effective conductivity = 0).</li>
                <li>This link does not change its own state, and it must be updated from outside,
                like from a controller aspect via the sim bus, etc.</li>
                </ul></li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Incompatible Types for QD State</b>: The QD state is typically input from some
        controller via the Trick simbus.  However, the simbus does not allow read/writes
        between different enumerated types, even if they have identical values.  If the controller
        does not declare its state parameter as the GunnsFluidSimpleQdState enumeration type, simbus
        cannot interface directly between the controller and this link.  To get around this, we
        typically use a custom GUNNS <i>Spotter</i> object to interface between the controller and
        the QD.  The spotter is added to the same network containing the QD,
        reads the controller's state via simbus as the controller's type,
        converts it to the QD's GunnsFluidSimpleQdState type and sets the QD's state via a setter
        method.  These spotter classes can be written for whatever controller type is needed in
        your sim environment.</li>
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
