<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSeparatorGas</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSeparatorGas.png" alt="default_img">

<h3><u>Background</u></h3>
<p><font color="red">NOTE:</font> This is an obsolete link. We recommend using the
[[GunnsFluidCondensingHxSeparator]] instead.</p>
<p>This extends [[GunnsFluidConductor]] with the gas network
side for a gas-liquid separator. This is a simpler version of the
[[GunnsFluidCondensingHxSeparator]].  This lacks the
condensing heat exchanger and slurper components of that link, and only models the separator drum itself.
This model works in conjunction with a
[[GunnsFluidSeparatorLiquid]] link in the same or
an external network.  This link sends the liquid pumped pressure & temperature of the
condensate to the liquid bus link and receives a liquid transfer demand mass flow rate.
The transferred liquid mass is removed from the drum. The separator can interface with a
motor model like a [[GunnsGasFan]] link; however this link does not
model shaft torque to send back to the motor.<p>
<p>This model can only condense water vapor (GUNNS_H2O fluid constituent).</p>
<p>This link assumes that the air passing through it has already been cooled to a point where water
condensation would have occurred. It treats the water vapor in the air stream as condensed and
removes it from the stream as long as the air's relative humidity is > 1. The removed water is added
directly to the separator drum.</p>
<p>Liquid water doesn't exist as a GUNNS fluid in this link; rather the liquid mass is tracked
internally in the model.  This link does not model evaporation and dryout.</p>
<p>Unlike most other pipe & HX links, this link does not model isentropic expansion. This link can
remove water vapor from the gas stream passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
The following diagram shows how the GunnsFluidSeparatorGas and GunnsFluidSeparatorLiquid links
interfaces for transferring of pumped condensate to the liquid network:
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidSeparatorGasConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Both nodes must be gas phase for this link to work properly.</li>
        <li>Water vapor (GUNNS_H2O) should be a fluid constituent in the network.</li>
        <li>As with normal conductors, try to combine conductors and this link in series
        into a single GunnsFluidSeparatorGas whenever possible to reduce network node count.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul> 
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>gasType</b> (default = FluidProperties::NO_FLUID, must = a fluid constituent in the
        network): Currently only water vapor is supported, so this should be FluidProperties::GUNNS_H2O.</li>
        <li><b>massExponent</b>: Same as the <b>wsMassExponent</b> term in
        [[GunnsFluidCondensingHxSeparator]].</li>
        <li><b>maxLiquidMass</b>: Same as the <b>wsMaxCondensate</b> term in
        [[GunnsFluidCondensingHxSeparator]].</li>
        <li><b>referenceSpeed</b>: Same as the <b>wsReferenceSpeed</b> term in
        [[GunnsFluidCondensingHxSeparator]].</li>
        <li><b>referencePressure</b>: Same as the <b>wsReferencePressure</b> term in
        [[GunnsFluidCondensingHxSeparator]].</li>
        <li><b>referenceRemovalRate</b> (default = 0, must be > 0): Similar to the
        <b>slurperFlowRateRef</b> term in
        [[GunnsFluidCondensingHxSeparator]].  This
        defines the rate at which water is removed from the air stream when the drum is spinning at
        the <b>referenceSpeed</b>.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].
        This malfunction blocks the main air flow path through the link. It does not affect condensate
        pumped to the liquid side.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>separatorSpeed</b>: Same as <b>motorSpeed</b> in [[GunnsGasFan]],
        this is the initial motor shaft speed for the separator drum.</li>
        <li><b>transferFlowRate</b>: Same as
        [[GunnsFluidCondensingHxSeparator]].</li>
        <li><b>liquidMass</b>: Same as the <b>hxCondensateMass</b> term in
        [[GunnsFluidCondensingHxSeparator]].</li>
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
