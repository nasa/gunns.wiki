<!DOCTYPE html>
<html>
<body>

<h1>GunnsElectUserLoadSwitch</h1>
<img src="gunnshow/docs/shapes/GunnsElectUserLoadSwitch.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends a [[GunnsBasicConductor]] with a built-in
[[Switch]] object feeding zero or more [[GunnsElectUserLoad]]
The User Load Spotter objects
reside elsewhere in the simulation, and this link holds pointers to them and cycles them in run-time.</p>
<p>The User Load Spotters are optional: if none are added, then this link reduces to being similar to
SwitchElect.  In this no-load case, the link allows current in either direction.</p>
<p>This link includes the same short-circuit malfunctions as [[GunnsElectShort]].  The electrical short is between downstream of the switch, and Ground.  It is parallel to the user loads.  The short malfunctions can be used to model a short to Ground in the user loads.</p>
<p>The Trick Input File is used to connect User Load Spotters to the link, described in detail below.</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>The picture below shows two typical cases.  In the first, we're using the link for its intended
purpose: feeding power to User Load Spotters thru a switch.  When the link has pointers to User Load
Spotters, it only allows its Port 1 (on the right) to be connected to the network Ground node.</p>
<p>In the second case, the link has no User Load Spotter pointers and its Port 1 can be connected to
any node, allowing the possibility of reverse current direction.</p>

<div align=center><img src="gunnshow/docs/shapes/GunnsElectUserLoadSwitchConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>If the link has pointers to User Load Spotters (more on that below), then Port 1 can only
        connect to the network Ground node, as shown in the first example above.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>

<p><b>Connecting User Loads:</b> The User Load Spotters (resistive or constant-power as desired)
must be defined somewhere in the sim.  They don't have to be in the same network drawing as this
link; they can be anywhere such as in another electrical or signal aspect for your model.
Prior the network initialization, User Load Spotters can be added to this link by passing their
address in a call to this link's <i>addUserLoad</i> method from the Trick Input File.</p>
<p>For example, if you have a GunnsElectResistiveUserLoad spotter in the sim at:
<i>SimObject.System.Subsystem.Elect.HeaterResistiveLoad</i>, and you want to power it from a
GunnsElectUserLoadSwitch at: <i>SimObject.Eps.SwitchCard.Rpc2</i>, then the Input File syntax would
be:</p>
<div align=center><i>SimObject.Eps.SwitchCard.Rpc2.addUserLoad(SimObject.System.Subsystem.Elect.HeaterResistiveLoad)</i></div>
<p>By default, a GunnsElectUserLoadSwitch starts with no User Load Spotters, and the above Input File command
must be used for each User Load to be added to the link.  There is no limit to how many User Load
Spotters the link can have.</p>
<p>Note that once the GunnsElectUserLoadSwitch link has been initialized, it can't accept any more
User Load Spotters.</p>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>switchResistance</b> (defaults to 0.0): Same as <b>defaultSwitchResistance</b> in
        [[Switch]].</li>
        <li><b>switchTripPriority</b> (defaults to 0.0): Same as <b>tripPriority</b> in
        [[Switch]].  If this is = 0, then over-current trips will be
        disabled in this link.  If set to > 0, then the over-current trips will be enabled.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (defaults to false): This blocks the effective conductance of
        the link, just like the blockage malfunction in a 
        [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b> Same as [[GunnsBasicConductor]].</li>
        <li><b>switchIsClosed</b> (defaults to false): Same as [[Switch]].</li>
        <li><b>switchPosTripLimit</b> (defaults to 0.0): Same as <b>posTripLimit</b> in
        [[Switch]].</li>
        <li><b>switchNegTripLimit</b> (defaults to 0.0): Same as <b>negTripLimit</b> in
        [[Switch]].</li>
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
