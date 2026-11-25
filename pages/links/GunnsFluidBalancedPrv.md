<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidBalancedPrv</h1>
<img src="gunnshow/docs/shapes/GunnsFluidBalancedPrv.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models an ideal balanced pressure reducing valve (downstream pressure regulator valve),
which reduces the pressure of the valve's through-flow to control the downstream pressure to a
desired pressure setpoint.  This is a simpler alternative to using the
[[GunnsFluidRegulatorValve]] link in some situations.
This is a 3-port link:
<ul>
<li>Port 0 - valve flow inlet, similar to a GunnsFluidValve.</li>
<li>Port 1 - valve flow exit, similar to a GunnsFluidValve.  Fluid flows through the valve between
Ports 0 and 1, just like a normal GunnsFluidValve.</li>
<li>Port 2 - reference pressure port.  The valve controls the downstream pressure setpoint relative
to this node's pressure.  Connecting this port to the Ground node causes the valve to control
absolute pressure. Connecting this to an ambient node causes the valve to control gauge pressure
relative to the ambient pressure.</li>
</ul>
<p>This link has several important advantages & disadvantages relative to GunnsFluidRegulatorValve,
and these should be considered when deciding which type of link to use.  The advantages of this link
are:
    <ul>
    <li>It is simpler to tune.</li>
    <li>It gives more stable output pressure & flow rate and avoids most chatter & overshoot.</li>
    <li>It doesn't need stability volumes on the inlet & exit nodes.</li>
    </ul></p>
<p>This link's simplifications and disadvantages are:
    <ul>
    <li>It doesn't have a leak-thru malfunction.  This can be worked around by placing a separate
    GunnsFluidLeak link in parallel.</li>
    <li>It doesn't have any stuck-to-position malfunctions.</li>
    <li>It can't model convective heat transfer with the wall.</li>
    <li>It can't model expansion cooling of gas flow-thru.</li>
    <li>There is no difference between crack & reseat pressure.  Rather, this valve simply has a
    single pressure setpoint.</li>
    <li>It is only good for single-constituent mixtures because it doesn't conserve constituent
    masses when inlet mixture is changing.  Mixtures are still allowed if you can accept this error.</li>
    <li>Similar to mixture, it doesn't conserve energy when inlet temperature is changing
    (errors are small).</li>
    <li>It can only control the immediate downstream node, whereas GunnsFluidRegulator can also
    control the upstream node or any other nearby node.</li>
    <li>It does not allow backflow.</li>
    </ul></p>
<p>Other important differences are:
    <ul>
    <li>This link models a linear drop in outlet pressure under load, whereas GunnsFluidRegularValve
    models the drop across the valve as the square of flow rate, like most conductors.</li>
    <li>It models "balanced" input -- output pressure & flow rate isn't affected by changing inlet
    pressure.  Outlet pressure is only affected by flow rate.</li>
    </ul></p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This has similar connections as GunnsFluidRegulatorValve except there is only one reference
pressure port instead of two.  The suggested connections are shown below:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidBalancedPrvConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 cannot connect to the Ground node.</li>
        <li>Ports 1 and 2 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>exitPressureDroop</b> (default = 0 (kPa*s/kg), must >= 0): This controls how much
        the outlet pressure drops below the regulated pressure setpoint per unit of mass flow. A
        value of zero acts like an ideal pressure source where there is no pressure drop.  Larger
        values cause more pressure drop per unit mass flow.  The outlet pressure drop (or "droop")
        is directly proportional to the flow rate by this term.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>malfPressureBiasFlag</b> (default = false): Initial state of the control pressure bias
        malfunction flag.</li>
        <li><b>malfPressureBiasValue</b> (default = 0.0 (kPa)): Initial bias value of the control
        pressure bias malfunction.  This value adds to the valve's <b>pressureSetpoint</b>, so a
        positive malfunction value causes the valve to control a higher pressure.</li>
        <li><b>pressureSetpoint</b> (default = 0.0 (kPa), must >= 0): This is the normal control
        setpoint that the regulator controls the exit pressure to.</li>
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
