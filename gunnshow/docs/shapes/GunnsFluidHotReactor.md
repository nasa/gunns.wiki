<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHotReactor</h1>
<img src="gunnshow/docs/shapes/GunnsFluidHotReactor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidReactor]] with a reaction
efficiency that is linearly dependent on the temperature of the fluid passing through the link. This
is similar to how [[GunnsFluidHotAdsorber]] extends
[[GunnsFluidAdsorber]].</p>
<p>Use this link rather than the simpler GunnsFluidReactor when you need reaction rates to be
dependent on temperature.</p>
<p>Similar to the GunnsFluidHotAdsorber, the reaction efficiency is a linear function of fluid
temperature, with the function specified as configuration data.  The resulting efficiency is limited
to (0-1), with zero being no reaction at all, and 1 being the full reaction rate that the
GunnsFluidReactor would normally produce.  The link models heat convection between the walls and
the fluid.  Note that unlike the adsorber link, the reaction efficiency calculation uses the fluid
inlet temperature <i>before</i> this convection takes place. All reactions use the same efficiency
value.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link is set up and connected to nodes in the same ways as a
[[GunnsFluidReactor]].</p>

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
        <li><b>reactions</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>reactionTypes</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>nReactions</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>compounds</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>compoundTypes</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>nCompounds</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>efficiencyBias</b>: Same as [[GunnsFluidHotAdsorber]].</li>
        <li><b>efficiencyScaleFactor</b>: Same as [[GunnsFluidHotAdsorber]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>totalMasses</b>: Same as [[GunnsFluidReactor]].</li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li>See [[GunnsFluidReactor]].</li>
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
