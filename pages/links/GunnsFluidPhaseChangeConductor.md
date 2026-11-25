<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidPhaseChangeConductor</h1>
<img src="images/GunnsFluidPhaseChangeConductor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidConductor]] with the ability to flow between nodes of different
liquid/gas phase.  This is useful for simplified modeling of phase change in a fluid flow, such as a
boiler or evaporator spray, or a condenser, since GUNNS can't automatically or realistically model
phase change due to pressure & temperature changes in the fluid.</p>

<p>The flow rate through the link is computed just like a regular [[GunnsFluidConductor]], driven by the
pressure difference between the liquid and gas nodes.  Port 0 is always the liquid side and Port 1 is
always the gas side.  Positive flow (Port 0 to Port 1) converts liquid to gas (evaporation), and
negative flow converts gas to liquid (condensation).  For a similar phase change driven by an input
power or heat rather than a pressure difference, see [[GunnsFluidPhaseChangeSource]].</p>

<p>This link only changes the phase of a single liquid/gas fluid type pair (water or ammonia, etc).
All fluid flowing through the link gets converted to an equal mass of the operating fluid type in the
phase of the receiving node.  Any other type of fluid constituent in a mixture flowing through the
link gets destroyed & replaced with the operating fluid type, so its constituent mass isn't conserved
even though total fluid mass is.</p>

<p>This link always does a 100% phase change on all the mass flow.  There are two options for how it
handles the temperature and heat of the phase change, selected by the <b>efficiency</b> configuration
parameter:</p>
        <ul>
        <li><b>efficiency</b> = 0: The fluid exits at the same temperature as the source node, and there
        is no heat of phase change.  This is a major simplification because realistically, the phase change
        and energy in the fluid are coupled.  Thus energy is not conserved in this option.</li>
        <li><b>efficiency</b> &ne; 0: The fluid exits at the saturation temperature of the operating
        fluid at the receiving node's pressure.  The link also computes a heat flux between the fluid and a
        wall, <b>mWallHeatFlux</b>, which you can send to a thermal aspect via the sim bus.  This models
        the heat that a boiler or condenser wall gives to, or takes from, the fluid for the phase change.
        The heat flux includes the sensible heat to bring the source fluid to the exit saturation
        temperature, plus the latent heat of vaporization at that temperature, scaled by the efficiency:
        <p align=center><b>mWallHeatFlux</b> = <b>efficiency</b> * &Delta;h * |&#7745;|</p>
        <ul>
        <li>For evaporation (positive flow), &Delta;h = h<sub>liquid</sub>(T<sub>in</sub>) -
        h<sub>liquid</sub>(T<sub>sat</sub>) - h<sub>vap</sub>(T<sub>sat</sub>), which is normally negative:
        heat flows from the wall into the fluid to boil it, and the wall cools.</li>
        <li>For condensation (negative flow), &Delta;h = h<sub>gas</sub>(T<sub>in</sub>) -
        h<sub>gas</sub>(T<sub>sat</sub>) + h<sub>vap</sub>(T<sub>sat</sub>), which is normally positive:
        heat flows from the fluid into the wall, and the wall warms.</li>
        <li>To keep the wall temperature from overshooting the fluid's saturation temperature, the wall heat
        flux is shut off when it would cool a wall that is already colder than the exit saturation
        temperature, or warm a wall that is already warmer than it.  For example, a boiler wall colder
        than the boiling point can't boil the fluid.  Note that the fluid still exits at the
        saturation temperature when this happens.</li>
        </ul></li>
        </ul>

<p>The wall temperature is an input to the link (<b>mWallTemperature</b>, normally written by the sim
bus from the wall node in a thermal network, or by the link's <i>setWallTemperature()</i> method), and
the wall heat flux is an output (<b>mWallHeatFlux</b>, or the <i>getWallHeatFlux()</i> method).
Positive <b>mWallHeatFlux</b> is heat going from the fluid into the wall.  The wall temperature is only
used to decide whether to shut off the wall heat flux, as described above.  It doesn't affect the flow
rate or the exit fluid temperature.</p>

<p>Unlike the regular [[GunnsFluidConductor]], this link doesn't model isentropic expansion: the
<b>expansionScaleFactor</b> is always zero and isn't in this link's configuration data.</p>

<p>For an example of this link, see the <i>nh3BoilerSpray</i> link in the Example Space Vehicle's
coolant loop network, <i>gunns/sims/networks/example_space_vehicle/ExampleCoolantLoopFluid.xml</i>,
which uses an efficiency of 0.8.  See [[Example Space Vehicle Sim|Example-Space-Vehicle-Sim]].</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The valid connection options are shown below:</p>
<div align=center><img src="images/GunnsFluidPhaseChangeConductorConnections.png" alt="default_img"></div>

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
        <li>If you use a non-zero <b>efficiency</b>, connect the link's wall temperature and wall heat flux
        to a thermal aspect via the sim bus, so the phase change heat is conserved.</li>
        </ul>

<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>liquidType</b> (default = FluidProperties::NO_FLUID, must be a liquid type present
        in the network, i.e. <i>FluidProperties::GUNNS_WATER</i>): This is the fluid type of the
        liquid phase of the fluid compound to be phase-changed (water, ammonia, etc.)  Remember that fluid
        type naming convention implies the phase: names with the compound molecular formula denote
        gas phase (i.e. H2O), whereas spelled-out names of the compound denote liquid phase (WATER).
        See [[Fluid Properties|Fluid_Properties]].</li>
        <li><b>gasType</b> (default = FluidProperties::NO_FLUID, must be a gas type present
        in the network, i.e. <i>FluidProperties::GUNNS_H2O</i>): This is the fluid type of the gas
        phase of the fluid compound to be phase-changed.  The gas type must have the same
        molecular weight as the <b>liquidType</b>.  This constrains you to using a
        liquid/gas pair of the same compound, such as WATER/H2O or AMMONIA/NH3, etc.</li>
        <li><b>efficiency</b> (default = 0.0): This scales the heat of phase change that is exchanged
        with the wall, as described above.  Use 0 to turn off the wall heat flux and keep the fluid at its
        inlet temperature.  Use a non-zero value to have the fluid exit at its saturation temperature and
        compute the wall heat flux, i.e. 1.0 for all of the phase change heat to come from or go to the
        wall.  This value isn't range-checked, but it should normally be in (0-1).</li>
        </ul>

<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>wallTemperature</b> (default = 0.0 (K), must be >= 0): The initial wall temperature.  This
        is only used when <b>efficiency</b> is non-zero.  It is normally overwritten every pass by the sim
        bus from the thermal aspect, but you should still set a realistic initial value.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Initialization errors:</b> The link throws an initialization exception if:
            <ul>
            <li>the <b>liquidType</b> or <b>gasType</b> is not in the network's fluid configuration,</li>
            <li>the <b>liquidType</b> and <b>gasType</b> have different molecular weights,</li>
            <li>the <b>gasType</b> is not a gas phase type, or the <b>liquidType</b> is not a liquid phase
            type, or</li>
            <li>the initial <b>wallTemperature</b> is negative.</li>
            </ul></li>
        <li><b>Port connection errors:</b> If Port 0 is mapped to a gas node or Port 1 to a liquid node,
        the link refuses the connection and issues a health & status warning ("must assign port 0 to Ground
        or a liquid node", etc.).  At initialization, this then causes a "Link has incomplete node
        mapping" initialization exception.  In run-time, the link stays connected to its previous node.
        Note that a node's phase comes from its initial fluid configuration, so check that the liquid
        node is initialized with a liquid fluid and the gas node with a gas mixture.</li>
        <li><b>No wall heat flux:</b> The wall heat flux is zero when <b>efficiency</b> is zero, when there
        is no flow, or when the wall temperature is on the wrong side of the exit saturation temperature
        to drive the phase change, i.e. the boiler wall is colder than the boiling point.  Check that the
        sim bus is writing the actual wall temperature to <b>mWallTemperature</b>.</li>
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
