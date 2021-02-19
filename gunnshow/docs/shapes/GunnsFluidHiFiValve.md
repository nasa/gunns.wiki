<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHiFiValve</h1>
<img src="gunnshow/docs/shapes/GunnsFluidHiFiValve.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends the [[GunnsFluidHiFiOrifice]] link with
a variable valve position for modeling all kinds of valves.  Similar to how
[[GunnsFluidValve]] extends 
[[GunnsFluidConductor]], this also adds a leak-through
malfunction.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link can be connected to nodes in the same ways as the
[[GunnsFluidConductor]].</p>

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
        <li><b>coefficientType</b>: Same as
        [[GunnsFluidHiFiOrifice]].</li>
        <li><b>coefficientValue</b>: Same as
        [[GunnsFluidHiFiOrifice]].</li>
        <li><b>throatDiameter</b>: Same as
        [[GunnsFluidHiFiOrifice]].</li> 
        <li><b>criticalReynolds</b>: Same as
        [[GunnsFluidHiFiOrifice]].</li> 
        <li><b>expansionScaleFactor</b>: Same as
        [[GunnsFluidConductor]].</li>
        <li><b>flowTuningFactor</b>: Same as
        [[GunnsFluidHiFiOrifice]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as
        [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as
        [[GunnsFluidConductor]].</li>
        <li><b>position</b>: Same as
        [[GunnsFluidValve]].</li>
        <li><b>malfLeakThruFlag</b>: Same as
        [[GunnsFluidValve]].</li>
        <li><b>malfLeakThruValue</b>: Same as
        [[GunnsFluidValve]].</li>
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
