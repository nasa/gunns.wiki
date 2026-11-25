<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHiFiValve</h1>
<img src="images/GunnsFluidHiFiValve.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models a valve using the higher-fidelity orifice flow equations of the
[[GunnsFluidHiFiOrifice]] link, which it extends.  Similar to how [[GunnsFluidValve]] extends
[[GunnsFluidConductor]], this adds:</p>
        <ul>
        <li>A variable valve position (0-1) that scales the effective flow area of the orifice, and</li>
        <li>A leak-thru malfunction for leaking through a closed or partially closed valve.</li>
        </ul>

<p>All of the flow behavior of the [[GunnsFluidHiFiOrifice]] still applies: choked and non-choked
gas flow, turbulent and laminar flow for gases and liquids, configuration with actual hardware
parameters (throat diameter and flow coefficient), and optional isentropic expansion cooling of gas.
See [[Hi-Fi Flows|Hi_Fi_Flows]] for more on the flow equations.  Like the orifice, this link does not
model forced heat convection with the walls, and does not modify the mixture of the fluid passing
through it.</p>

<p>The effective throat area of the valve is:</p>
<p align=center><i>A<sub>eff</sub></i> = <b>position</b> * <i>A<sub>throat</sub></i> * (1 - <b>malfBlockageValue</b>)</p>
<p>where <i>A<sub>throat</sub></i> = &pi;/4 * <b>throatDiameter</b><sup>2</sup>, and the blockage term
only applies when the blockage malfunction is active.  Since the flow rate through an orifice is
proportional to its area, the flow rate is linear with valve position, all else being equal.</p>

<p>When the leak-thru malfunction is active, the link converts the desired leak mass flow rate into
an equivalent leak area, based on the flow conditions (pressures, densities and flow regime) across
the valve on the previous pass.  The effective throat area is then the larger of the position-based
area above and the leak area.  The leak area is only recomputed when the malfunction value changes,
so after the malfunction is started, the actual leak rate will vary naturally with the pressures
across the valve, as a real leak would.  The leak area is limited to no more than the full throat
area.</p>

<p>This link is meant to be the base class for other hi-fi valve types, and it defines a valve
<i>State</i> enumeration (CLOSED, OPENING, TRANSITIONING, CLOSING, OPEN) for their use.  This class
itself doesn't use it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link can be connected to nodes in the same ways as the
[[GunnsFluidConductor]].</p>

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
        <li><b>coefficientType</b>: Same as [[GunnsFluidHiFiOrifice]].</li>
        <li><b>coefficientValue</b>: Same as [[GunnsFluidHiFiOrifice]].  This is the flow coefficient
        of the valve when fully open.</li>
        <li><b>throatDiameter</b>: Same as [[GunnsFluidHiFiOrifice]].  This is the diameter of the
        valve's flow passage at its narrowest point when fully open.</li>
        <li><b>criticalReynolds</b>: Same as [[GunnsFluidHiFiOrifice]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>flowTuningFactor</b>: Same as [[GunnsFluidHiFiOrifice]].  This also scales the
        conversion of the leak-thru malfunction rate to leak area, so the initial leak rate matches the
        malfunction value regardless of the tuning.</li>
        </ul>

<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].  This reduces the effective throat
        area of the valve as described above.</li>
        <li><b>position</b> (default = 0.0, must be (0-1)): Initial valve position.
                <ul>
                <li>A value of 1.0 is fully open (effective area = the full throat area), and a value of
                0.0 is fully closed (zero effective area).</li>
                <li>This link does not change its own valve position, and it must be updated from
                outside, like from a valve controller model via the sim bus, or by calling the link's
                <i>setPosition()</i> method.</li>
                <li>This valve position is effectively the fraction of the max throat area open to the
                flow.  Depending on the physical valve type, this is not the same thing as the angular
                position of the valve handle, etc.  Any needed conversion between the physical position of
                a piece of valve hardware and this position term must be done outside this link, such as
                in a valve controller model.</li>
                </ul></li>
        <li><b>malfLeakThruFlag</b> (default = false): Initial state of the leak-thru malfunction
        activation flag.</li>
        <li><b>malfLeakThruValue</b> (default = 0.0 (kg/s), must be >= 0): The initial leak flow rate of
        the leak-thru malfunction.  This is the leak rate that the link will produce at the flow
        conditions when the malfunction is started.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>The leak-thru malfunction doesn't leak:</b> The leak area is computed from the previous
        pass's flow conditions across the valve, at the moment the malfunction is activated or its
        value is changed.  If there is no pressure difference across the valve at that moment, no
        leak area can be computed, and the valve won't leak until the malfunction is restarted.
        Activate the malfunction when there is a pressure difference across the valve.  Otherwise,
        once there is a pressure difference, turn the malfunction flag off and back on, or change the
        malfunction value.  Re-entering the same value while the malfunction stays active doesn't
        restart it.</li>
        <li><b>Flow rate higher than expected:</b> The position is only checked to be within (0-1) at
        initialization.  The link doesn't limit it at run-time, so a position above 1 written by a
        controller model will increase the flow area beyond the throat area.  Make sure your valve
        controller limits the position to (0-1).</li>
        <li><b>Initialization errors:</b> In addition to the [[GunnsFluidHiFiOrifice]] configuration
        checks, the link throws an initialization exception if the initial <b>position</b> is outside
        (0-1) or the <b>malfLeakThruValue</b> is negative.</li>
        </ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li><i>gunns/aspects/fluid/hi-fi/GunnsFluidHiFiValve.hh</i></li>
        <li>[[Hi-Fi Flows|Hi_Fi_Flows]]</li>
        </ul>
</p>


</body>
</html>
