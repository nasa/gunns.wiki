<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidShadow</h1>
<img src="gunnshow/docs/shapes/GunnsFluidShadow.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This class inherits [[GunnsFluidPotential]],
and is placed on a node to force its fluid
contents to match an externally supplied set of fluid properties.  This causes the
node to effectively shadow a fluid in an external network.  It also outputs the node's
fluid properties, so that it can be paired with another GunnsFluidShadow link,
allowing two nodes to switch between shadowing each other.  This is useful in a
master/slave relationship between two networks.</p>
<p>This link is very similar to [[GunnsFluidExternalDemand]]
but differs in a few key ways:
<ul>
<li>This link constrains the port 1 node fluid to the incoming fluid properties the same way fluid
demand does, but does not output a demand flux.</li>
<li>The link has 2 modes, shadowing active and inactive.  The port 1 node fluid is only set to the
incoming fluid properties when shadowing is active.  When the link is not shadowing, it outputs its
node's fluid properties, but otherwise has no effect on the node.</li>
<li>Can accept incoming and format output fluid mixture information as either mass fractions, mole fractions, or
partial pressures.</li>
</ul></p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This picture shows how the GunnsFluidShadow link should be connected to the node it controls.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidShadowConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to the Ground node. This port is optional.  If not drawn, GunnsDraw will automatically connect it to the Ground node.</li>
        <li>Port 1 must connect to a non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Unlike GunnsFluidExternalDemand, the port 1 node can be capacitive.  In fact, for networks
        that use this link to shadow each other, capacitive nodes are the most important nodes to shadow.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].
        This should be set as an "ideal" pressure source, so we recomment a value of 1.0E+15.</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].
        The expansion effect is not modeled in this link and this term has no effect.</li>
        <li><b>controlTarget</b> (default = 0): This is the target value for the link's <b>mShadowActiveControl</b>
        to match for shadowing to be active.  The <b>mShadowActiveControl</b> term is usually input from
        the user or another model via simbus, etc.  When it equals <b>controlTarget</b>, shadowing is
        active, otherwise it is inactive.  This allows two shadow links to switch
        between shadowing each other based on the same input term.  For instance if one shadow link
        configures <b>controlTarget</b> = 1 and the other link = 0, then when the same <b>mShadowActiveControl</b>
        control is sent to both links and switches between 1 and 0, the two shadow links switch between
        shadowing each other.</li>
        <li><b>mInputMixtureType</b> (default = GunnsFluidUtils::MASS_FRACTION): This tells the link
        what format the incoming fluid mixture array is in (MASS_FRACTION, MOLE_FRACTION, or PARTIAL_PRESSURE)
        so it can format the data properly for its internal use when shadowing is active.</li>
        <li><b>mOutputMixtureType</b> (default = GunnsFluidUtils::MASS_FRACTION): This tells the link
        how to format the outgoing fluid mixture array (MASS_FRACTION, MOLE_FRACTION, or PARTIAL_PRESSURE)
        for use by the receiving party.</li>
        <li><b>externalConfig</b></li> (default = NULL, must != NULL): Similar to [[GunnsFluidExternalDemand]],
        this must be set to the address of an External Fluid Config object that defines the types and
        order of fluid constituents in the incoming fluid mixture array.</li>
        <li><b>convertToType</b> (default = FluidProperties::NO_FLUID): Same as [[GunnsFluidExternalSupply]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].
        This malfunction only affects the "idealness" of the pressure source when shadowing is active.
        When fully blocked and shadowing is active, the link still controls the node contents mixture and temperature
        but cannot affect its pressure.  This malfunction has no effect when shadowing is inactive.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>sourcePressure</b> (default = 0.0 (kPa), and non-zero magnitudes should be positive and between E-15 and E+15):
        This is the initial ideal source pressure value.  It is usually overridden by incoming pressure
        information when shadowing is active.</li>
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
