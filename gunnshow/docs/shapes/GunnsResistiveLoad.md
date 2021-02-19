<!DOCTYPE html>
<html>
<body>

<h1>GunnsResistiveLoad</h1>
<img src="gunnshow/docs/shapes/GunnsResistiveLoad.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is used to create a simple switched resistive electrical load within a GUNNS network without the
overhead associated with using User Loads.
This link extends [[GunnsElectricalResistor]] with a
built-in [[Switch]] object, similar to how
[[SwitchElect]]
extends [[GunnsBasicConductor]]. It uses the
built-in Switch object as both the resistive load and an on/off control for it.  The switch's
resistance is used as the total resistance of the simulated load in series with the switch.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsBasicConductor. Usually you will want to connect
Port 1 to Ground, since most equipment loads in an electrical system discharge to the circuit return line, which we usually
model as referenced to Ground.  This saves
on the number of nodes in the network. Placing many of these links in parallel, sharing the same
input node, creates a simple model of a switch card without the overhead of using the full-blown
[[SwitchCardElect]] link.  The picture below shows an example of using
these links to model a 4-switch card.  Note that the [[GunnsElectUserLoadSwitch]] link provides more flexibility
for modeling switch cards in this fashion, with User Loads.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsResistiveLoadConnections.png" alt="default_img"></div>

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
        <li><b>loadResistance</b>: Same as <b>resistance</b> in
        [[GunnsElectricalResistor]].  This is the total
        resistance of the load when it is on, in series with the switch when it is closed.</li>
        <li><b>electricalEfficiency</b>: Same as
        [[GunnsElectricalResistor]].</li>
        <li>The following parameters configure the built-in Switch object:</li>
            <ul>
            <li><b>underVoltageLimit</b> (default = 0 (V), must be >= DBL_EPSILON): This is passed to
            the <b>minVoltage</b> configuration parameter in the [[Switch]].
            It also defines the lower input voltage limit above which the power supply to the load
            is valid.</li>
            <li><b>switchResistance</b> (default = 0): This is passed to the <b>defaultSwitchResistance</b>
            configuration parameter in the [[Switch]].  Other than satisfying
            the Switch's configuration validation checks, this value isn't used in the network --
            this link's <b>loadResistance</b> term is used instead.</li>
            <li><b>posTripLimit</b> (default = 0): Same as [[Switch]].</li>
            <li><b>negTripLimit</b> (default = 0): Same as [[Switch]].</li>
            <li><b>tripPriority</b> (default = 0): Same as [[Switch]].</li>
            </ul>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
        <li>The following parameters initialize the built-in Switch object:</li>
            <ul>
            <li><b>initialSwitchPosition</b> (default = true): This is passed to the
            <b>switchIsClosed</b> input parameter in the [[Switch]].</li>
            </ul>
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
