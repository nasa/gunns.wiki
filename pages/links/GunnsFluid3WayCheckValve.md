<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluid3WayCheckValve</h1>
<img src="gunnshow/docs/shapes/GunnsFluid3WayCheckValve.png" alt="default_img">
<!---->
<h3><u>Background</u></h3>
<p>This class models the fluid aspect of a three-way check valve. It is identical to a normal 3-way 
valve, but controls its own position based on the difference in pressure drop across path A and B. 
When this difference is within the minimum pressure differential range, the valve will stay at half 
open.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluid3WayCheckValvePressPlot.png" width="800"></div>
<p>If valve position is relative to flow path B, the above graph is reflected across the y-axis.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>
<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>No two ports may connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same usage rules as [[GunnsFluid3WayValve]] and
        [[GunnsFluidCheckValve]] </li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>positionPathB</b>: Same as [[GunnsFluid3WayValve]].</li>
        <li><b>maxConductivityA</b>: Same as [[GunnsFluid3WayValve]].</li>
        <li><b>maxConductivityB</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>expansionScaleFactorA</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>expansionScaleFactorB</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>thermalLengthA</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>thermalLengthB</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>thermalDiameterA</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>thermalDiameterB</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>surfaceRoughnessA</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>surfaceRoughnessB</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>rateLimit</b>: Same as [[GunnsFluidCheckValve]].
        <li><b>openPressureA</b> (default = 0.0 (kPa)): This is the difference between the pressure drop   
        across path A and the pressure drop across path B that will cause path A to be fully open. 
        Similar to openPressure in [[GunnsFluidCheckValve]]
        <li><b>openPressureB</b> (default = 0.0 (kPa)): Same as openPressureA, but uses pressure drop B - 
        pressure drop A, and applies to path B.
        <li><b>minPressureDiff</b> (default = 0.0 (kPa), must be < openPressureA and openPressureB):
        This pressure defines the range at which the valve is "stuck" at halfway open. If the difference
        in pressure drop across path A and path B is in the range [-minPressureDiff, minPressureDiff],
        the valve position will be 0.5. This prevents chatter at pressure differences very close to 0.
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>position</b>: Same as [[GunnsFluid3WayValve]].</li>
        <li><b>wallTemperatureA</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>wallTemperatureB</b>: Same as [[GunnsFluid3WayValve]].
        <li><b>malfStuckFlag</b>: Same as [[GunnsFluidCheckValve]].
        <li><b>malfFailToFlag</b>: Same as [[GunnsFluidCheckValve]].
        <li><b>malfFailToValue</b>: Same as [[GunnsFluidCheckValve]].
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
