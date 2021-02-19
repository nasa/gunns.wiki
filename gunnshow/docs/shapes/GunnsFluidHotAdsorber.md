<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHotAdsorber</h1>
<img src="gunnshow/docs/shapes/GunnsFluidHotAdsorber.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidAdsorber]] with an
adsorption/desorption efficiency that is linearly dependent on the temperature of the fluid passing
through the link.</p>
<p>Use this link rather than the simpler GunnsFluidAdsorber when you need adsorption/desorption to
be dependent on temperature or automatically switch between adsorption & desorption.</p>
<p>Most physical adsorbers, such as activated charcoal, tend to adsorb when cold and desorb when hot.
To model this, the efficiency is a linear function of fluid temperature, with the function specified
as configuration data.  The resulting efficiency can be positive or negative - for positive values,
the link adsorbs just like the base GunnsFluidAdsorber class, using this efficiency value.  For
negative values, the link switches to desorbing, and desorbs at the constant desorption rate.  The
link models heat convection between the walls and the fluid, and the adsorption efficiency
calculation uses the fluid exit temperature resulting from this convection.</p>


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
        <li><b>gasType</b>: Same as [[GunnsFluidAdsorber]].</li>
        <li><b>efficiency</b>: This value is not used by this link, and can be left = 0.  Instead,
        the efficiency function of temperature is defined with the <b>efficiencyBias</b> and 
        <b>efficiencyScaleFactor</b> terms below.</li>
        <li><b>maxAdsorbtionRate</b>: Same as [[GunnsFluidAdsorber]].</li>
        <li><b>maxAdsorbedMass</b>: Same as [[GunnsFluidAdsorber]].</li>
        <li><b>desorbtionRate</b>: Same as [[GunnsFluidAdsorber]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].
        Note that the heat convection controlled by these terms is applied to the exiting fluid temperature,
        and that exit temperature is used as the input to the adsorption efficiency function.</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>efficiencyBias</b> (default = 0): This is the intercept in the line equation for efficiency.</li>
        <li><b>efficiencyScaleFactor</b> (default = 0 1/K): This is the slope in the line equation for efficiency.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>desorbtionCycle</b>: Same as [[GunnsFluidAdsorber]].</li>
        <li><b>adsorbedMass</b>: Same as [[GunnsFluidAdsorber]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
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
