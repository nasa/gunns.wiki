<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidPhaseChangeConductor</h1>
<img src="gunnshow/docs/shapes/GunnsFluidPhaseChangeConductor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidConductor]] with the ability
to flow between nodes of different liquid/gas phase. This is useful for simplified modelling of
phase change in a fluid flow, as GUNNS can't yet automatically
or realistically model phase change due pressure & temperature changes in the fluid.</p>
<p>This link only changes the phase of a single liquid/gas fluid type pair (water or ammonia, etc).
All fluid flowing through the link gets converted to an equal mass of the operating fluid type in
the phase of the receiving node.  Any other type of fluid constituent in a mixture flowing
through the link gets destroyed & replaced with the operating fluid type, so its constituent mass
isn't conserved even though total fluid mass is.</p>
<p>This link always does a 100% phase change on all the mass flow without changing the temperature of
the fluid passing through it. This is a major simplification because realistically, the phase change
and energy in the fluid are coupled in a complex way that GUNNS can't yet model.  Thus, energy is not
conserved in this link.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>The valid connection options are shown below:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidPhaseChangeConductorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to either a liquid node or the Ground node.</li>
        <li>Port 1 must connect to either a gas node or the Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>To strictly conserve mass, follow these rules:
            <ul>
            <li> The liquid node should contain 100% mixture of the <b>liquidType</b>.  In general,
            mixtures of liquids shouldn't be used in GUNNS anyway.</li>
            <li> The gas node should contain 100% mixture of the <b>gasType</b> if the flow can go
            from the gas to liquid side.  However, a mixture of multiple gasses can be used in the
            gas node if the flow will always be in the positive (liquid-to-gas) direction.</li>
            </ul></li>
        <li>If strictly conserving mass isn't a requirement, then you can skip the above rules and
        the link will still otherwise work.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductance</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>liquidType</b> (default = FluidProperties::, must be a liquid type present
        in the network, i.e. <i>FluidProperties::GUNNS_WATER</i>): This is the fluid type of the
        liquid phase of the fluid compound to be phase-changed (water, ammonia, etc.)  Remember that fluid
        types naming convention imply the phase: names with the compound molecular formula denote
        gas phase (i.e. H2O), whereas spelled-out names of the compound denote liquid phase (WATER).</li>
        <li><b>gasType</b> (default = FluidProperties::, must be a gas type present
        in the network, i.e. <i>FluidProperties::GUNNS_H2O</i>): This is the fluid type of the gas
        phase of the fluid compound to be phase-changed.  The gas type must have the same 
        molecular weight as the <b>liquidType</b>.  This constrains you to using a 
        liquid/gas pair of the same compound, such as WATER/H2O or AMMONIA/NH3, etc.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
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
