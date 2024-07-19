<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidReliefValve</h1>
<img src="gunnshow/docs/shapes/GunnsFluidReliefValve.png" alt="default_img">

<h3><u>Background</u></h3>
<p>Except where noted here, this link is identical to the [[GunnsFluidRegulatorValve]].</p>
<p>This link models a pressure relief valve, which modulates its position to maintain
a sensed control pressure below a crack pressure.  This model is identical to the
regulator valve except in the direction of
pressure control: whereas the regulator tries to prevent under-pressure by maintaining pressure <i>above</i>
the crack pressure, the relief valve prevents over-pressure by maintaining pressure <i>below</i> the crack
pressure.</p>
<p>The valve position behaves opposite of the regulator valve with respect to the control pressure, as shown below.
As the control pressure rises above the "crack" pressure (<b>1</b>), the valve quickly opens towards the "pop"
position (<b>2</b>).  As control pressure continues to rise, the valve will continue to open (along <b>3a</b>) until it either
reaches full open at the "full-open" pressure, or until the control pressure begins to decrease
again. In the former case, once control pressure begins to decrease below the full-open pressure, the
valve will begin to close (along <b>4</b>) until it reaches the pop pressure.  In the latter case (shown by the blue line <b>3b</b>),
which happens when the control pressure starts to decrease before the valve reached full-open, the valve
holds its current position as control pressure decreases until it picks up the closing slope (<b>4</b>)
and begins to close again.  When closing past the pop pressure, the valve quickly closes to fully closed (<b>5</b>).
These paths are all determined by config data as described below.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidReliefValveAsciiArt.png" alt="default_img"></div>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>The most common way to use a relief valve is in an assembly with a regulator valve as shown below.
The relief valve is usually there to prevent bursting the lines if the regulator valve fails open.
In this example we have the regulator and relief valve both regulating the gauge pressure of Node 1
relative to the ambient Node 2.  Relief flow goes out of the lines to the ambient environment.  To
avoid the relief and regulator valves fighting each other over control of the Node 1 pressure, the
crack & reseat pressures of the relief valve are set higher than the reseat pressure of the regulator.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidReliefValveAssembly.png" alt="default_img"></div>
<p>As with the regulator valve, the relief valve's pressure ports can be hooked up to any combination
of nodes in the network, for maximum flexibility.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 (the flow ports) cannot connect to the same non-Ground node.</li>
        <li>Ports 2 and 3 (the control pressure ports) cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>rateLimit</b>: Same as [[GunnsFluidCheckValve]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>reseatPressure</b> (default = 0.0 (kPa, must be < <b>crackPressure</b>)): This is the
        control pressure at and below which the valve will move to fully closed.</li>
        <li><b>crackPressure</b> (default = 0.0 (kPa, must be < <b>fullOpenPressure</b>)): This is the control pressure at and above
        which the valve will begin to open.</li>
        <li><b>fullOpenPressure</b> (default = 0.0 (kPa)): This is the control pressure at and above
        which the valve will move to fully open.</li>
        <li><b>popPosition</b>: Same as [[GunnsFluidRegulatorValve]].</li>
        <li><b>popSlopeScale</b>: Same as [[GunnsFluidRegulatorValve]].</li>
        <li><b>inletDependencyCoeff0</b> Same as [[GunnsFluidRegulatorValve]], applying this bias to the relief pressure.</li>
        <li><b>inletDependencyCoeff1</b> Same as [[GunnsFluidRegulatorValve]], applying this bias to the relief pressure.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>position</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfLeakThruFlag</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfLeakThruValue</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfPressureBiasFlag</b>: Same as [[GunnsFluidRegulatorValve]].</li>
        <li><b>malfPressureBiasValue</b>: Same as [[GunnsFluidRegulatorValve]].</li>
        <li><b>setPointPressureBias</b>: Same as [[GunnsFluidRegulatorValve]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfPreviousFlag (malfStuckFlag)</b>: Same as [[GunnsFluidCheckValve]].</li>
        <li><b>malfCurrentFlag (malfFailToFlag)</b>: Same as [[GunnsFluidCheckValve]].</li>
        <li><b>malfCurrentValue (malfFailToValue)</b>: Same as [[GunnsFluidCheckValve]].</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Valve Chatter</b>: Same as [[GunnsFluidRegulatorValve]].</li>
        <li><b>Pressure Overshoot</b>: Similar to [[GunnsFluidRegulatorValve]],
        this happens when the control pressure is decreasing and overshoots
        the reseat pressure before the valve can fully close. This has the same fixes as the regulator valve.</li>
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
