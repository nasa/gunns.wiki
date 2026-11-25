<!DOCTYPE html>
<html>
<body>

<h1>EpsConstantPowerLoad</h1>
<img src="gunnshow/docs/shapes/EpsConstantPowerLoad.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsBasicConductor]] with the ability
to create a constant power dissipation in the conductor.  It modulates its internal conductance <i>G</i>
according to:</p>
<p><div align=center>G = P / V<sup>2</sup>,</div></p>
<p>where <i>P</i> is the desired power dissipation and <i>V</i> is the voltage drop across the link.
As the voltage drops, the link increases <i>G</i> to maintain the constant <i>P</i>, and so on.
The link has a minimum voltage below which it switches off, setting <i>G = 0</i>, mainly to avoid
dividing by zero but also for network stability.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as [[GunnsBasicConductor]].
The picture below shows how it is typically used:</p>
<div align=center><img src="gunnshow/docs/shapes/ConstantPowerLoadConnections.png" alt="default_img"></div>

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
        <li><b>defaultConductivity</b>: Same as [[GunnsBasicConductor]].
        This link does not use this config term, so you can leave it zero.</li>
        <li><b>defaultPower</b> (default = 0.0 (W), must be >= 0): This defines the default constant
        power value that will be dissipated in the link.</li>
        <li><b>minimumVoltageLimit</b> (default = 0.0 (W), must be >= 0): This defines the minimum
        voltage <i>across</i> the link (not input voltage).  When the actual voltage across the link
        is below this value, the link switches off by setting its conductance to zero (open-circuit).
        Note that the output port does not have to connect to the Ground node, thus we distinguish
        between voltage across the link vs. input voltage.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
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
