<!DOCTYPE html>
<html>
<body>

<h1>GunnsLiquidCentrifugalPump</h1>
<img src="gunnshow/docs/shapes/GunnsLiquidCentrifugalPump.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This extends [[GunnsGasFan]] with a model of liquid cavitation.
This can be used to model all types of liquid axial, radial, or mixed-flow centrifugal (constant-head)
pumps.  If a cavitation model is not needed, you can use the GunnsGasFan link instead ("Gas"
and "Liquid" in these link names only distinguish which has the liquid cavitation model.) This link should
<i>not</i> be used for positive displacement (constant-volume) pumps such as pistons, etc.  For
those types of pumps, use the [[GunnsLiquidDisplacementPump]]
link instead.</p>
<p>The only difference between this link and the GunnsGasFan is the inclusion of the liquid cavitation
model.  In all other respects, this is identical to the GunnsGasFan with similar set-up, tuning and
issues.</p>
<p>The cavitation effect can be triggered by user command and automatically when the pump inlet
pressure drops below the liquid vaporization pressure. Note that this link doesn't have a direct
parameter for pump <a href = "http://en.wikipedia.org/wiki/NPSH">NPSH</a>.  Instead, the inlet network
node is assumed to be at the lowest-pressure point in the pump inlet, and its pressure is used
to model the cavitation. The pump's suction head can be tuned relative to the rest of the system via
the conductivity of links flowing into the inlet node.</p>
<p>The cavitation model has two components, both of which are configured in the GunnShow drawing:
        <ul>
        <li>Full cavitation: A long-period degrade of the pump pressure rise and flow rate, starting from the onset
        of cavitation and ending with a complete or partial reduction in pressure and flow after a
        configured duration. This simulates a buildup and complete flooding of the impeller with
        gas bubbles.</li>
        <li>Partial cavitation: A random noise on the pressure and flow with a sudden onset that
        washes out over time. This simulates the forming or arrival of gas bubbles at the pump inlet
        creating turbulence and vibrations in the pump, which are then gradually cleared downstream.</li>
        </ul></p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsGasFan.</p>


<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsGasFan]].</li>
        <li>Additionally, you should always include a [[GunnsFluidAccum]]
        or similar link near the pump inlet to maintain the pump inlet pressure.  This is a real-world
        design practice, enables realistic triggering of the cavitation model, and avoids unrealistic
        problems with inlet pressures (see the note on negative inlet pressures in
        [[GunnsGasFan]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul> 
        <li><b>maxConductivity</b>: Same as [[GunnsFluidPotential]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>referenceDensity</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceSpeed</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceCoeff0</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceCoeff1</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceCoeff2</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceCoeff3</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceCoeff4</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceCoeff5</b>: Same as [[GunnsGasFan]].</li>
        <li><b>bestEfficiency</b>: Same as [[GunnsGasFan]].</li>
        <li><b>referenceQBep</b>: Same as [[GunnsGasFan]].</li>
        <li><b>filterGain</b>: Same as [[GunnsGasFan]].</li>
        <li><b>driveRatio</b>: Same as [[GunnsGasFan]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>checkValveActive</b>: Same as [[GunnsGasFan]].</li>
        <li><b>liquidType</b> (default = FluidProperties::NO_FLUID, must be a GUNNS liquid fluid type):
        The liquid type that is used in this pump.  In general, liquid types should not be mixed in
        nodes, and the pump should only see this one type.</li>
        <li><b>autoCavitationDuration</b> (default = 0 s, must >= 0): This sets the default duration
        of the full and partial cavitation effects when they are triggered automatically by the
        model.</li>
        <li><b>autoCavitationAmplitude</b> (default = 0 kPa): This sets the amplitude of the partial
        cavitation pressure noise effect when it is triggered automatically by the model.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>sourcePressure</b>: Same as [[GunnsFluidPotential]].</li>
        <li><b>motorSpeed</b>: Same as [[GunnsGasFan]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>enableAutoCavitation</b> (default = false): This sets whether the auto-cavitation
        model is initially enabled. We recommend you set this to enabled (true), as modeling
        cavitation helps avoid unrealistic signatures when the pump inlet is starved.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li>Same as [[GunnsGasFan]]. Additionally, the negative
        inlet pressure problem can be further avoided by enabling the auto-cavitation model (set
        <b>enableAutoCavitation</b> = true). In reality all liquid pumps will cavitate before their
        inlet pressures can reach zero. Enabling this model causes the pump to cavitate, and the
        resulting source pressure drop reduces the suction pulled on the inlet.</li></ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li>N/A</li>
        </ul>
</p>


</body>
</html>
