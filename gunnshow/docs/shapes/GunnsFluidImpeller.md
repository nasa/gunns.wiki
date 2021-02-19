<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidImpeller</h1>
<img src="gunnshow/docs/shapes/GunnsFluidImpeller.png" alt="default_img">

<h3><u>Background</u></h3>
<p><b>Note:</b> this link has been obsoleted by the [[GunnsGasFan]] link.  We recommend using that link instead.
This link has been deprecated and gives deprecated warnings during compilation and run-time initialization.</p>
<p>This extends [[GunnsFluidPotential]] with a simplified model
of a fluid impeller.  This is basically [[GunnsGasFan]] without the
impeller performance curve, power & torque model.  Pressure created does not depend on flow rate, so
this is equivalent to a GunnsGasFan with a flat performance curve, i.e. its curve coefficients 1-5
all equal to zero.  It retains the <a href = "http://en.wikipedia.org/wiki/Affinity_laws">Affinity Laws</a>
governing the effect of spin speed and inlet density on pressure.</p>
<p>Use this link in lieu of the more complicated GunnsGasFan or
[[GunnsLiquidCentrifugalPump]] when you need a more
idealized impeller model and do not need to send torque back to a dynamic motor model.  This can be used in
either gas or liquid systems, but it lacks a liquid cavitation model.</p>
<p>This link should <i>not</i> be used for positive displacement (constant-volume) pumps such as pistons, etc.  For
those types of pumps, use the appropriate displacement pump link instead.</p>
<p>This link models isentropic expansion and convection heat transfer between the fluid and the
fan/pipe wall, similar to other pipe & HX links. This link does not modify the mixture of the fluid
passing through it.</p>


<h3><u>How To Use in GunnsDraw/u></h3>
<p>This link has the same connection rules as GunnsFluidPotential. Multiple impellers can be staged
in any combination, either in parallel or series, and in sympathetic or opposing directions. However,
they do not interact with each other in a realistic way.</p>


<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidPotential]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul> 
        <li><b>maxConductivity</b>: Same as [[GunnsFluidPotential]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>referenceDensity</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceSpeed</b>: Same as [[GunnsGasFan]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>sourcePressure</b> (default = 0, must >= 0): This defines the pressure the impeller
        will create at the <b>referenceDensity</b> and <b>referenceSpeed</b> values.
        Pressure varies with speeed and density by the fan Affinity Laws.</li>
        <li><b>motorSpeed</b>: Same as [[GunnsGasFan]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li>This link is avoids most of the potential stability problems with GunnsGasFan, but it is
        still susceptible to the negative inlet pressure problem (see the Common Problems in
        [[GunnsGasFan]]).</li>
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
