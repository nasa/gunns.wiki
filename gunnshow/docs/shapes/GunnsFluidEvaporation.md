<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidEvaporation</h1>
<img src="gunnshow/docs/shapes/GunnsFluidEvaporation.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models evaporation of a liquid pool into a gas volume, by the equation given below.
The evaporation rate <i>&#7745;</i> is proportional to the difference between the saturation pressure
<i>P<sub>sat</sub></i> and the current vapor partial pressure <i>PP</i>, an evaporation coefficient
<i>C<sub>evap</sub></i>, and the liquid pool surface area (roughly represented by the liquid pool mass <i>m</i>
and an exponent coefficient <i>C<sub>mass</sub></i>):</p>
<div align=center>&#7745; = (P<sub>sat</sub> - PP) * C<sub>evap</sub> * m<sup>C<sub>mass</sub></sup></div>
<p></p>
<p>The liquid pool can either be in the same network or a different network than the gas volume.
This allows you the option of leaking from a separate liquid network into a gas network, or combining
them as desired.  The equation above is computed on the liquid side, using gas information from the
gas side.  The evaporation rate <i>&#7745;</i> is simultaneously removed from the liquid pool node
and added to the gas node.</p>
<p>The liquid can be a mixture, such as Propylene Glycol & Water (GUNNS_PG40, etc.) In such cases,
this models evaporation of one specific constituent out of that mixture (i.e. the water). However
since GUNNS mixed liquid types have fixed mixtures that can't change, we can't model removing only
water from the PG mix.  We remove an adjusted mass of the PG mix from the liquid node that would
contain the same water mass as the mass of water vapor added to the gas side, so that we conserve the
total water mass. The limitation is that the mass of the other liquid constituents are not conserved.</p>
<p>Here are limitations & assumptions of this link:</p>
        <ul>
        <li>The liquid pool has equal temperature as the air.</li>
        <li>We don't model the heat of phase change.</li>
        <li>Mixture changes to the liquid pool due to evaporation of a single species from its
        solution has no effect on evaporation rate.</li>
        <li>Effect of bulk gas velocity around the liquid pool, which normally increases evaporation
        rate, is ignored. The evaporation coefficient can be tuned to account for a particular
        velocity.</li>
        <li>Liquid pool displacement of the gas volume is neglected.</li>
        <li>This doesn't do condensation from gas back to the liquid pool.</li>
        <li>This doesn't do boiling of the liquid pool when the liquid pressure is below saturation.</li>
        </ul>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>See the aspect diagrams below for examples of how to connect this link in your drawings.  For the
separate networks case, there are actually 2 evaporation links, one in each network, that interact
via the sim bus and combine to model the single eveporation effect.  In the same network case, one
evaporation link connects from the liquid pool node to the gas node.</p>
<p>In both cases, the evaporation link on the liquid side requires there to be a
[[GunnsFluidAccum]] link to represent the pooled
liquid mass.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidEvaporationAspects.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 (the liquid side) must connect to either a liquid node or Ground.  It cannot
        connect to a liquid node unless the <b>liquidPoolAccum</b> configuration data points to an
        accumulator link.</li>
        <li>Port 1 (the gas side) must connect to either a gas node or Ground.</li>
        <li>Both ports cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>gasType</b> (default = <i>FluidProperties::NO_FLUID</i>): This is the single gas
        constituent type that the liquid evaporates into, as a <i>FluidProperties::FluidType</i>
        enumeration value. If evaporating into water vapor, for example, this would be
        <i>FluidProperties::GUNNS_H2O</i>.  This field must be set to an actual gas constituent
        (not <i>NO_FLUID</i>) present in the gas-side network.</li>
        <li><b>evaporationCoeff</b> (default = 0 (1/s/kPa), must be >= 0): This controls how the
        evaporation rate scales with vapor pressure.  This is the <i>C<sub>evap</sub></i> term in the
        Background description above.</li>
        <li><b>poolMassExponent</b> (default = 0, must be within +/- 10): This configures how the
        liquid pool surface area scales with liquid pool mass.  For instance if the entire pool forms
        one big sphere due to surface tension in micro-gravity, you'd use 0.667 because the area of
        a constant-density (i.e. liquid) sphere is proportional to mass<sup>2/3</sup>.  This is the
        <i>C<sub>mass</sub></i> term in the Background description above.</li>
        <li><b>liquidPoolAccum</b> (default = 0): This is the address of the liquid pool accumulator
        link.  For the gas-side evaporation link in the separate networks case, this can be left 0.
        When this link connects to a liquid node, this term must point to the accumulator link. For
        example, if the accumulator link's name in the network is <i>liquidPool</i>, then this value
        would be <i>&network->liquidPool</i>.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].
        This malfunction reduces the evaporation rate from the equation given above.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].
        A value of 1 stops evaporation completely, and 0 has no effect.</li>
        <li><b>gasTotalPressure</b> (default = 0 (kPa), must be >= 0): This initializes the gas-side
        total pressure, which is used to pressurize the liquid pool accumulator.  Refer to the
        Evaporation Aspect Diagram (separate networks) above. This term allows you to operate this
        link in a liquid-side only mode if you don't want to drive <i>mGasTotalPressure</i> via the
        sim bus.</li>
        <li><b>vaporPotential</b> (default = 0 (kPa), must be >= 0): This initializes the value of
        (<i>P<sub>sat</sub></i> - <i>PP</i>) in the equation above, which drives evaporation rate.
        This allows you to operate this link in a liquid-side only mode if you don't want to drive
        <i>mPotentialDrop</i> via the sim bus.  </li>
        <li><b>evaporationRate</b> (default = 0 (kg/s), must be >= 0): This initializes the value of
        evaporation rate <i>&#7745;</i> in the equation above, for the gas-side link if you don't
        want to drive <i>mFlowRate</i> via the sim bus.</li>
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
