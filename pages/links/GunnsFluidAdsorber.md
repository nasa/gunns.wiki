<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidAdsorber</h1>
<img src="gunnshow/docs/shapes/GunnsFluidAdsorber.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidConductor]] with a simple model
of sorption and desorption of a single constituent out of or into the fluid stream passing through
the link.  Both <i>adsorption</i> (material deposited on the surface of the adsorbent) and
<i>absorption</i> (material permeates the absorbant volume) are modeled and treated exactly the same.</p>
<p>Any any given time, link is either adsorbing or desorbing, and this mode is driven from external
to the link.<p> 
<p>When adsorbing, the link adsorbs a fraction of the available operating constituent passing through
the link up to a maximum adsorption rate.  The fraction adsorbed is given by an efficiency parameter.
During desorption, the link desorbs the constituent at a given constant rate. The link keeps track
of the adsorbed mass contained on (or within) the sorbing material.  The link has a maximum limit on
how much adsorbed mass it can contain - when this limit is reached, it stops adsorbing.  Likewise,
the link stops desorbing when the adsorbed mass reaches zero.</p>
<p>Sorption/desorption rates are independent of temperature. For temperature-dependent
sorption/desorption, use a [[GunnsFluidHotAdsorber]].<p>
<p>Like most fluid conductors, this link models the isentropic expansion effect of pressure drop on
the exiting gas.  Like most valves and pipes, this link also models heat convection between the
walls/sorption mass surface and the fluid.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link can be connected to nodes in the same ways as a
[[GunnsFluidConductor]].</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>gasType</b> (default = FluidProperties::NO_FLUID, must not be FluidProperties::NO_FLUID):
        This is the fluid constituent to be sorbed.  Note that even though this says "gas" type, the
        link would work with a liquid constituent.  Fluid mixtures are not advisable in GUNNS, but
        a single-constituent liquid could be sorbed.</li>
        <li><b>efficiency</b> (default = 0, must be (0-1)): This is the fraction of available
        <b>gasType</b> constituent mass passing through the link that is adsorbed.</li>
        <li><b>maxAdsorbtionRate</b> (default = 0 kg/s, must be >= 0): This is the maximum rate at which
        the <b>gasType</b> constituent mass passing through the link can be adsorbed.</li>
        <li><b>maxAdsorbedMass</b> (default = 0 kg, must be >= 0): This is the maximum adsorbed mass of
        the <b>gasType</b> constituent that can be stored in the link.</li>
        <li><b>desorbtionRate</b> (default = 0 kg/s, must be >= 0): This is the constant rate of desorption
        of the <b>gasType</b> constituent.</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>desorbtionCycle</b> (default = false): This is the initial value of the
        adsorption/desorption mode flag.  True is for desorption and false is for adsorption.</li>
        <li><b>adsorbedMass</b> (default = 0 kg, must be >= 0): This is the initial adsorbed mass of the
        <b>gasType</b> constituent contained within the link.</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>mTcEfficiency</b> (default = 0): This can be left 0 if the adsorber is not to adsorb
        any TC's.  Otherwise this is given the address of a Trace State object in the network that
        defines the adsorption efficiency for each TC type.  For instance, a Trace State called
        <i>FilterTcEfficiencies</i> would be given here as <i>&FilterTcEfficiencies</i>.  Each value
        in the Trace State object should be in the range of (0-1).</li>
        <li><b>mTcMaxAdsorbedMass</b> (default = 0): This can be left 0 if the adsorber is not to adsorb
        any TC's.  Otherwise this is given the address of a Trace State object in the network that
        defines the maximum mass, in (kg), of each TC that it can adsorb.  For instance, a Trace State called
        <i>FilterTcMaxMasses</i> would be given here as <i>&FilterTcMaxMasses</i>.  Each value
        in the Trace State object should be >= 0.</li>
        <li><b>mTcAdsorbedMass</b> (default = 0): This can be left 0 if the adsorber is not to adsorb
        any TC's.  Otherwise this is given the address of a Trace State object in the network that
        defines the initial mass, in (kg), of each TC that it has already adsorbed.  For instance, a
        Trace State called <i>FilterTcMasses</i> would be given here as <i>&FilterTcMasses</i>.
        Each value in the Trace State object should be >= 0.</li>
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
