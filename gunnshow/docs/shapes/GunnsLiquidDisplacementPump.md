<!DOCTYPE html>
<html>
<body>

<h1>GunnsLiquidDisplacementPump</h1>
<img src="gunnshow/docs/shapes/GunnsLiquidDisplacementPump.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This extends [[GunnsGasDisplacementPump]] with a model
of liquid cavitation. This can be used to model all types of liquid positive displacement
(constant-volume) pumps.  If a cavitation model is not needed, you can use the GunnsGasDisplacementPump
link instead ("Gas" and "Liquid" in these link names only distinguish which has the liquid cavitation
model, and therefore which is <i>recommended</i>.) This link should <i>not</i> be used for centrifugal
(constant-head) pumps.  For those types of pumps, use the
[[GunnsLiquidCentrifugalPump]] link instead.</p>
<p>The only difference between this link and the GunnsGasDisplacementPump is the inclusion of the
liquid cavitation model.  In all other respects, this is identical to the GunnsGasDisplacementPump
with similar set-up, tuning and issues.</p>
<p>See the description of the cavitation effect in the
[[GunnsLiquidCentrifugalPump]] link. Cavitation is modeled
the same for liquid centrifugal and displacement pumps.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsGasDisplacementPump.</p>


<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidSource]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsGasDisplacementPump]].</li>
        <li>Pay careful attention to the issues and recommendations with using liquid in the
        [[GunnsGasDisplacementPump]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul> 
        <li><b>cycleVolume</b>: Same as [[GunnsGasDisplacementPump]].</li>
        <li><b>driveRatio</b>: Same as [[GunnsGasFan]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>checkValveActive</b>: Same as [[GunnsGasFan]].</li>
        <li><b>liquidType</b>: Same as [[GunnsLiquidCentrifugalPump]].</li>
        <li><b>autoCavitationDuration</b>: Same as [[GunnsLiquidCentrifugalPump]].</li>
        <li><b>autoCavitationAmplitude</b>: Same as [[GunnsLiquidCentrifugalPump]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsGasDisplacementPump]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidSource]].</li>
        <li><b>flowDemand</b>: This inherited term from the base class is not used by this model, and
        it can be left zero.</li> 
        <li><b>motorSpeed</b>: Same as [[GunnsGasFan]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>enableAutoCavitation</b>: Same as [[GunnsGasDisplacementPump]].
        We recommend you set this to enabled (true), as modeling cavitation helps avoid unrealistic
        signatures when the pump inlet is starved.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li>Same as [[GunnsGasDisplacementPump]]. Pay
        careful attention to the issues and recommendations with using liquid.</li></ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li>N/A</li>
        </ul>
</p>


</body>
</html>
