<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHatch</h1>
<img src="gunnshow/docs/shapes/GunnsFluidHatch.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidValve]] with some additional effects
that become significant for large cross-section openings, such as a hatch:
<ul>
<li>It models fluid molecular diffusion between the connected volumes.</li>
<li>It models fluid thermal conduction between the connected volumes.</li>
</ul>
<p>Although this link is called a "hatch", it can be used for any generic flow conductor in which
thermal conduction and/or molecular diffusion are desired between the two nodes.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The GunnsFluidHatch can be hooked up to nodes in exactly the same way that regular fluid conductors can.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>The nodes on both ports should be capacitive and have volume, unless they are the Ground
        node.</li>
        <li>Same as [[GunnsFluidConductor]]. However, normally this link
        would be used to connect two nodes that have large volumes, for which molecular diffusion and
        thermal conduction create significant mass & heat flows.  Placing another conductor in series
        with this breaks these effects between the two nodes.  Therefore it is not recommended to
        place other conductors in series with this link.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>length0</b> (default = 0.0 (m), <b>length0</b> + <b>length1</b> must be > 0): Distance from the hatch (or center of the conductor)
        to the center of the volume on Port 0.</li>
        <li><b>length1</b> (default = 0.0 (m), <b>length0</b> + <b>length1</b> must be > 0): Distance from the hatch (or center of the conductor)
        to the center of the volume on Port 1.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>position</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfLeakThruFlag</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfLeakThruValue</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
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
