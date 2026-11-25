<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidPipe</h1>
<img src="images/GunnsFluidPipe.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models a length of pipe or tubing with forced convection heat transfer between the
pipe wall and the fluid flowing through it.  It extends [[GunnsFluidConductor]], so its flow
behavior (conductivity, blockage malfunction and optional isentropic expansion cooling) is identical
to the conductor.  What it adds is the wall heat transfer.  As such it is functionally identical to a
[[GunnsFluidValve]] without the valve position and leak-thru malfunction, or to a 1-segment
[[GunnsFluidHeatExchanger]].</p>

<p>The heat transfer is computed each pass from the flow rate and the fluid properties, and the
pipe geometry you provide:</p>
        <ul>
        <li>The convective heat transfer coefficient <i>h</i> is computed for forced convection in a
        pipe with circular cross-section, from the Reynolds number of the flow, the fluid's thermal
        conductivity and the pipe's inner diameter and surface roughness.  Laminar flow is assumed to be
        fully developed with uniform wall temperature (Nusselt number = 3.66).  Turbulent flow uses the
        Gnielinski correlation, and the transition regime is interpolated between the two.</li>
        <li>The wall surface area <i>A</i> is the inner surface of the equivalent circular pipe:
        <i>A</i> = &pi; * <b>thermalDiameter</b> * <b>thermalLength</b>.</li>
        <li>The fluid exit temperature exponentially approaches the wall temperature, assuming the wall
        is at a uniform temperature along the whole length:
        <i>T<sub>out</sub> = T<sub>wall</sub> + (T<sub>in</sub> - T<sub>wall</sub>) * e<sup>-hA / (&#7745; c<sub>p</sub>)</sup></i>.
        The <i>hA</i> term is limited to 100 * &#7745; * c<sub>p</sub> to avoid numerical
        problems at low flow rates.</li>
        <li>The resulting heat flux from the fluid to the wall is the change in the fluid's enthalpy:
        <i>Q</i> = &#7745; * (<i>h<sub>in</sub></i> - <i>h<sub>out</sub></i>).  This is positive
        when the fluid is warmer than the wall and is heating it.</li>
        </ul>

<p>The fluid exits the pipe at the new temperature, so the heat transfer affects the downstream node.
The link does not modify the mixture of the fluid passing through it.  The heat transfer works for flow
in either direction.</p>

<p>The pipe wall temperature is an input to the link, and the wall heat flux is an output.  These are
normally connected via the sim bus to a node in a thermal network representing the pipe wall, so
that the fluid and the wall exchange heat with each other:</p>
        <ul>
        <li>Input <b>mWallTemperature</b> (K): write this from the wall node's temperature in the
        thermal network (i.e. a [[GunnsThermalCapacitor]] link's temperature).</li>
        <li>Output <b>mWallHeatFlux</b> (W): read this and write it into the thermal network as a heat
        flux onto the wall node, such as through a [[GunnsThermalSource]] link or one of the
        [[GunnsThermalCapacitor]]'s <b>mExternalHeatFlux</b> terms.  Note the sign: positive
        <b>mWallHeatFlux</b> is heat going into the wall.</li>
        </ul>

<p>If the convection heat transfer isn't needed, use a plain [[GunnsFluidConductor]] instead, since
it is slightly cheaper.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The GunnsFluidPipe can be hooked up to nodes in exactly the same ways that regular fluid conductors can.</p>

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
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].  Note that the isentropic
        expansion is applied to the fluid before the wall heat transfer is calculated, so the fluid
        entering the heat transfer calculation has already been cooled by this effect.</li>
        <li>The following 3 parameters govern the convection heat transfer between the pipe wall and
        the fluid passing through it.  This effect is optional - leaving <b>thermalLength</b> or
        <b>thermalDiameter</b> = 0 turns this effect off.
                <ul>
        <li><b>thermalLength</b> (default = 0.0 (m), should be >= 0): This is the length of an
        equivalent circular cross-section pipe for the heat convection effect.  The longer this
        length, the more heat will exchange between the wall and the fluid, and the more the fluid exit
        temperature will approach the wall temperature.</li>
        <li><b>thermalDiameter</b> (default = 0.0 (m), should be >= 0): This is the inner diameter of
        an equivalent circular cross-section pipe for the heat convection effect.  It is used both for
        the wall surface area and for the heat transfer coefficient.  Heat exchange increases with
        decreasing diameter.</li>
        <li><b>surfaceRoughness</b> (default = 0.0 (m), should be >= 0): This is the average surface
        roughness height of the inner surface of the equivalent circular cross-section pipe for the heat
        convection effect.  Heat exchange increases with increasing roughness in turbulent flow.  Note
        that a roughness of zero does not cause zero convective heat flux.  Roughness is typically many
        orders of magnitude smaller than the tube diameter.  Machined steel has a roughness typically
        on the order of 1E-6 m, for instance.</li>
                </ul></li>
        </ul>

<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>wallTemperature</b> (default = 0.0 (K), must be >= 0): The initial pipe wall temperature
        for heat convection calculations.  This is normally overwritten every pass by the sim bus from
        the thermal aspect, so it mainly matters if you don't connect a thermal aspect.  Even so, you
        should set a realistic value here, since the default 0 K would chill the fluid towards absolute
        zero until the sim bus writes the actual wall temperature.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Fluid is chilled to very cold temperatures:</b> If <b>thermalLength</b> and
        <b>thermalDiameter</b> are both non-zero, the fluid exchanges heat with the wall, so the wall
        temperature must be valid.  Make sure <b>wallTemperature</b> is initialized to a realistic
        value, and that the sim bus is writing the actual wall temperature to <b>mWallTemperature</b>
        if you have a thermal aspect.</li>
        <li><b>Energy isn't conserved between the fluid and thermal aspects:</b> The heat removed from
        or added to the fluid is reported in <b>mWallHeatFlux</b>.  If the heat transfer is enabled but
        this output isn't written to the thermal aspect, the heat leaves the system.  Also, because the
        wall temperature and heat flux are exchanged between the aspects via the sim bus, usually with a
        lag of one pass, the wall node's thermal capacitance must be large enough relative to the heat
        flux to avoid oscillations.  See the
        <i>Wall Temperature-Heat Flux Instability</i> discussion on the [[GunnsFluidHxDynHtc]] page.</li>
        <li><b>Negative geometry values:</b> The link only validates the <b>wallTemperature</b> input
        (it throws an initialization exception if it is negative).  It does not check
        <b>thermalLength</b>, <b>thermalDiameter</b> or <b>surfaceRoughness</b>, so make sure these
        are not negative.</li>
        </ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li><i>gunns/aspects/fluid/conductor/GunnsFluidPipe.hh</i></li>
        <li>The heat transfer coefficient and convection functions in <i>gunns/core/GunnsFluidUtils.hh</i>.</li>
        </ul>
</p>


</body>
</html>
