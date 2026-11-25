<!DOCTYPE html>
<html>
<body>

<h1>SwitchElect</h1>
<img src="gunnshow/docs/shapes/SwitchElect.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsBasicConductor]] with a
built-in [[Switch]] object, similar to how
[[GunnsResistiveLoad]]
extends [[GunnsElectricalResistor]].  It embeds a Switch
object in a link that can be used in a GUNNS basic network.  Whereas the GunnsResistiveLoad is used
as both a switch and a resistive load in series, this SwitchElect link is usually only used to model
a switch by itself, and loads are placed downstream in the network as separate links.  Note however
that the Switch's resistance creates a resistive load all by itself, so it can be used by itself as
a resistive load in a network.  An example of this is shown below.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsBasicConductor. The picture below shows various
typical uses, though they can be arranged in any way you'd use a real switch in an electrical circuit.
There are 4 SwitchElect links arranged in parallel, which could represent a 4-switch card,
similar to the [[GunnsResistiveLoad]] example.</p>
    <ul>
    <li><i>Switch_0</i> is shown feeding a
    [[EpsConstantPowerLoad]] link.</li>
    <li><i>Switch_1</i> is shown feeding a
    [[GunnsBasicConductor]] link used as a resistive load.</li>
    <li><i>Switch_2</i> is shown feeding a
    [[PowerBusElect]] link, which itself feeds more loads.  This is
    a typical architecture in an electrical distribution system.</li>
    <li><i>Switch_3</i> is shown going straight to Ground.  This is a shortcut to modeling a resistive
    load, where we use the switch's built-in resistance to also include the resistance of a downstream
    load.  This is functionally similar to the <i>Switch_1</i> example except this way saves a node
    in the network.</li>
    </ul>
<div align=center><img src="gunnshow/docs/shapes/SwitchElectConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>config</b> (default = 0, must call a GunnsElectSwitchUtilConfigData constructor): This link
        configures the built-in [[Switch]] object differently than
        [[GunnsResistiveLoad]].  Unlike the latter, which has
        its own individual config parameters that are passed to the Switch object, this link uses a
        single SwitchConfigData object, which you must construct here.  The syntax to enter into this
        field is that of calling the C++ object constructor.  For example:<br><br>
        <div align=center><i>GunnsElectSwitchUtilConfigData(0.005, false, false, 105.0, false, 0, 1, false)</i></div>
        <br>The contructor arguments are the individual configuration data parameters listed in
        [[Switch]] (defaultSwitchResistance = 0.005, overCurrentProtection =
        false, etc).
        </li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>inputData</b> (default = 0, must call a GunnsElectSwitchUtilInputData constructor): Similar to the
        <b>config</b> parameter, this link initializes the Switch using a single SwitchInputData
        object, which you must construct here.  The syntax to enter into this
        field is that of calling the C++ object constructor.  For example:<br><br>
        <div align=center><i>GunnsElectSwitchUtilInputData(false, 0, true, 500.0, -500.1)</i></div>
        <br>The contructor arguments are the individual input data parameters listed in
        [[Switch]] (switchMalfFlag = false, switchMalfValue = 0, etc).
        </li>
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
