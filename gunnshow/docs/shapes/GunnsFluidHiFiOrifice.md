<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHiFiOrifice</h1>
<img src="gunnshow/docs/shapes/GunnsFluidHiFiOrifice.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models fixed-area thin orifice devices such as restriction plates, orfice plates, venturi tubes,
etc. It is similar to the generic [[GunnsFluidConductor]] link,
but with these main differences:</p>
        <ul>
        <li>It implements higher-fidelity flow equations for choked and non-choked gas flows,</li>
        <li>It implements turbulent and laminar flow for gas & liquids,</li>
        <li>It is configured with actual hardware parameters such as diameter and flow coefficient,
        as opposed to the generic GUNNS conductivity.</li>
        </ul>
<p>Liquid flows still use the same Bernoulli equation as GunnsFluidConductor.</p>
<p>The link can optionally model the istentropic cooling of a gas as it expands across the pressure
drop, and the amount of this effect can be tuned.  This link does not model any other thermal effects
and no other changes to the fluid passing through it are done. This link does not model forced heat
convection with the walls.<p>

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
        <li><b>coefficientType</b> (default = <i>GunnsFluidHiFiOrificeConfigData::DISCHARGE_COEFF)</i>:
        There are several definitions of the "flow coefficient" of an orifice, and this term selects
        the one you want to use. This determines how the link interprets the <b>coefficientValue</b>
        term below. This allows you to use the type of value that may be quoted in the vendor
        documentation for the orifice you are modeling, for convenience. The options are:</li><br>
                <ul>
                <li><i>GunnsFluidHiFiOrificeConfigData::DISCHARGE_COEFF</i>: This is the
                <a href = "https://en.wikipedia.org/wiki/Discharge_coefficient">Coefficient of
                Discharge</a>, also denoted as C<sub>d</sub>.  When this option is used, the value
                must be > 0 and <= 1, and it is dimensionless.  In lieu of vendor documentation, you
                may be able to derive a suitable C<sub>d</sub> value from theory and other orifice
                geometry parameters.  There is a discussion of this theory 
                <a href = "http://www.daerospace.com/HydraulicSystems/OrificeFlowDesc.php">here</a>.</li><br>
                <li><i>GunnsFluidHiFiOrificeConfigData::FLOW_FACTOR</i>: This is the
                <a href = "https://en.wikipedia.org/wiki/Kv_%28flow_factor%29">Flow Factor</a>, also
                denoted as K<sub>v</sub>.  When this option is used, the value is in units of (m3/h)
                and must be > 0 and <= (53447 * <b>throatDiameter</b><sup>2</sup>).</li><br>
                <li><i>GunnsFluidHiFiOrificeConfigData::FLOW_COEFF</i>: This is the
                <a href = "https://en.wikipedia.org/wiki/Flow_coefficient">Flow Coefficient</a>, also
                denoted as C<sub>v</sub>.  This is basically the Imperial units equivalent of K<sub>v</sub>.  When this
                option is used, the value is in units of US gallons/minute and must be > 0
                and <= (46232 * <b>throatDiameter</b><sup>2</sup>).</li>
                </ul><br>
        <li><b>coefficientValue</b> (default = 0.0, must be > 0 and max value depends on the 
        <b>coefficientType</b>, described above): This is the value of the coefficient of the type
        specified by <b>coefficientType</b>.  Higher values will make the orifice flow
        a higher flow rate at a given pressure across it.</li><br>
        <li><b>throatDiameter</b> (default = 0.0 (m2), must be > 0): This is the width of the orifice
        passage at its narrowest point.  This is typically given in the vendor documentation for the
        device.</li><br> 
        <li><b>criticalReynolds</b> (default = 0.0, must be >= 0): This is an optional term to
        define the Reynolds number at which the orifice transitions between turbulent and laminar
        flow. In vendor documentation, this may be called the Critical or Breakpoint Reynolds number.
        If left zero, the orifice will always be in turbulent flow all the way down to zero
        flow.  You only need this value when your valve will primarily flow in the laminar regime
        and want its linear flow vs. pressure flow profile.  Example values are:</li><br>
                <ul>
                <li>20 for sharp-edge orifice,</li>
                <li>80 for rounded-off orifice,</li>
                <li>80 - 2300 for a short-tube orifice.</li>
                <li>Values > 2300 are generally not possible for orifices, but we don't limit the
                value.</li>
                </ul><br>
        <li><b>expansionScaleFactor</b>: Same as
        [[GunnsFluidConductor]].</li><br>
        <li><b>flowTuningFactor</b> (default = 1.0, must be >= 0): This is an optional term to further tweak the
        valve performance if needed. Similar to the concept of tuning conductivity in regular GUNNS
        fluid conductors, a higher value here increases flow and a lower value decreases flow.</li><br>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as
        [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as
        [[GunnsFluidConductor]].</li>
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
