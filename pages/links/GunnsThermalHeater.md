<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalHeater</h1>
<img src="images/GunnsThermalHeater.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models the thermal aspect of an electrical heater: it takes the electrical power
consumed by the heater and applies it as a heat flux to one or more nodes in a thermal network.  It
assumes a constant resistive load with no thermal capacitance of its own -- any thermal mass of the
heater element itself should be modeled with a node and [[GunnsThermalCapacitor]] in the network.</p>

<p>This link extends [[GunnsThermalSource]], and is identical to it except for one thing: it adds
an electrical power input term, <b>mPowerElectrical</b> (W).  Every pass, the heater sets the
source's demanded flux equal to this electrical power, then the base class applies the
<b>tuningScalar</b>, malfunctions and flux distribution fractions to produce the heat flux into each
node:</p>

<p align=center><i>heat flux into port i</i> = <b>fluxDistributionFractions</b>[i] * <b>tuningScalar</b> * <b>mPowerElectrical</b></p>

<p>The <b>tuningScalar</b> represents how well the heater converts electrical power into heat.
Normally this is 1.0, since all of the electrical power dissipated in a resistive heater ends up as
heat somewhere.</p>

<p>The <b>mPowerElectrical</b> input is normally written to the link from the electrical aspect of
the heater via the sim bus, such as the actual power of a resistive user load in an electrical
network.  It can also be set by calling the link's <i>setPowerElectrical()</i> method.  The
Thermal Desktop-based <i>ThermalNetwork</i> class sets its heater powers this way -- see
[[Thermal Desktop and Thermal Registry Networks|Thermal_Desktop_and_Thermal_Registry_Networks]].</p>

<p>The heater's primary malfunction in the thermal aspect is the blockage malfunction, which models
the heater consuming electrical power without that heat reaching its nodes.  The flux override
malfunction from the base class is also available, and forces the total heat flux to a given value
regardless of the electrical power input.</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>This is a variable-port link like [[GunnsThermalSource]], and is connected to nodes in the same
way: it can connect to any number of 1 or more nodes.  The following illustrates how we typically set
up and connect the various aspects for a model of an electrical heater.  The electrical aspect of
the heater, in this case a GunnsElectResistiveUserLoad attached to a [[GunnsElectUserLoadSwitch]],
determines the actual power consumed by the heater.  That power is written to the
GunnsThermalHeater's <b>mPowerElectrical</b> via the sim bus.  A thermostat model in the signal
aspect senses the heated node's temperature and commands the user load on and off:</p>

<div align=center><img src="images/GunnsThermalHeaterAspect.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsThermalSource]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsThermalSource]].</li>
        <li>Make sure something writes the heater's electrical power to <b>mPowerElectrical</b> every
        pass, normally the sim bus.  Otherwise the heater will apply no heat.</li>
        </ul>

<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>tuningScalar</b> (default = 1.0): This scales the electrical power to get the total
        heat flux, before it is distributed to the ports.  This can have any value, but is normally
        1.0.  This value combines with the blockage malfunction but has no effect when the flux
        override malfunction is used.</li>
        <li><b>fluxDistributionFractions</b> (default = 0, must be a curly-braced set of comma-separated
        values, i.e. {0.9, 0.07, 0.03}, each between (0-1) and all sum to 1.0): This defines what
        fraction of the total heat flux each port receives.  The number of values in the set must
        match the number of ports you have defined by connected nodes, and fractions are assigned to
        the ports in order.  See [[GunnsThermalSource]] for more details.</li>
        </ul>

<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): This is the initial value of the link's
        blockage malfunction flag.  When active (true), the total heat flux is reduced by the
        <b>malfBlockageValue</b> fraction.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): This is the initial fraction of
        the heat flux that is blocked when the blockage malfunction is active.  The total heat flux is
        multiplied by (1 - <b>malfBlockageValue</b>), so a value of 1.0 blocks all heat from reaching
        the nodes.</li>
        <li><b>demandedFlux</b> (default = 0.0 (W), must be >= 0): This is inherited from
        [[GunnsThermalSource]], but it has no lasting effect in the heater, because the heater
        overwrites the demanded flux with <b>mPowerElectrical</b> on every pass.  You can leave it
        at the default value.</li>
        <li><b>malfFluxOverrideFlag</b> (default = false): This is the initial value of the link's
        flux override malfunction flag.  When active (true), the <b>malfFluxOverrideValue</b> is
        used as the total heat flux in lieu of the electrical power.  This overrides the blockage
        malfunction when both are active.</li>
        <li><b>malfFluxOverrideValue</b> (default = 0.0 (W)): This is the initial total heat flux to
        use for the flux override malfunction.  It can have any value.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>The heater applies no heat:</b> The electrical power input <b>mPowerElectrical</b>
        starts at zero and is not part of the input data, and the <b>demandedFlux</b> input is
        overwritten by it each pass.  Make sure that the sim bus (or your own code via
        <i>setPowerElectrical()</i>) is writing the heater's power to <b>mPowerElectrical</b>.</li>
        <li><b>Initialization errors:</b> These are the same as for [[GunnsThermalSource]]: the
        <b>fluxDistributionFractions</b> must not be empty, must have the same number of values as
        the link has ports, each must be in the range (0-1), and they must add up to 1.0.  The
        <b>demandedFlux</b> input must not be negative.</li>
        </ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li><i>gunns/aspects/thermal/GunnsThermalHeater.hh</i></li>
        <li><i>gunns/aspects/thermal/GunnsThermalSource.hh</i></li>
        </ul>
</p>


</body>
</html>
