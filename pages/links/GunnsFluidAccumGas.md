<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidAccumGas</h1>
<img src="gunnshow/docs/shapes/GunnsFluidAccumGas.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This extends [[GunnsFluidAccum]] to add the effect of gas
pressurizing the liquid in the accumulator.</p>
<p>Most real-world accumulators are gas-charged, and most accumulator scenarios in GUNNS networks
will involve gas pressure affecting the contained liquid somehow, so this link gets used more often
than GunnsFluidAccum.</p>
<p>The gas that surrounds the liquid is represented by the
gas node, replacing the Ground node from GunnsFluidAccum.  The pressure of this gas is added to the
bellows pressure on the liquid.  Like with the bellows, the gas pressure has no effect on the liquid
pressure when the bellows reaches completely empty or full.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>The picture below shows how to connect accumulators in a network.  The liquid and gas nodes can be
connected to further liquid & gas plumbing via other links.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidAccumConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 (the cloud side) must always connect to a non-Ground node containing gas.</li>
        <li>Port 1 (the blue side) must always connect to a non-Ground node containing liquid.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidAccum]].</li>
        <li>Note that this link applies capacitance to the gas node and maintains the gas node contents
        itself, so no other capacitive links, tanks, accumulators, etc should be connected to it.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>minConductivityScale</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>accumVolume</b>: Same as [[GunnsFluidAccum]]. The
        minimum gas volume of the accumulator, when the bellows is at 100% full, is equal to this
        volume times the <b>minChamberVolPercent</b>, for simplicity.  The actual gas volume then
        exchanges with liquid volume as the bellows position empties.</li>
        <li><b>minChamberVolPercent</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>minChamberVolDeadBandPercent</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>forceBellowsMaxRate</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>editHoldTime</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>minTemperature</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>maxTemperature</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>maxPressure</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>springCoeff0</b>: Same as [[GunnsFluidAccum]].  Direct
        contact between the gas and liquid can be simulated by setting all of the spring coefficients
        to zero.  This causes the liquid pressure to be equal to the gas pressure with no bellows in
        between.  The gravity affect can be added to this if desired.</li>
        <li><b>springCoeff1</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>springCoeff2</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>gasMaxConductivity</b> (default = 0 m2, must >= 0): Like the liquid
        <b>maxConductivity</b> in [[GunnsFluidAccum]], this models
        the opening through which gas flows in and out of the accumulator's gas volume, just like a
        [[GunnsFluidConductor]]. A higher conductivity allows
        faster flow in and out of the accumulator, but too high a value can make the model unstable.
        You should tune this to correspond to the real orifice area -- see the GunnsFluidConductor
        notes on tuning.</li>
        <li><b>gasMinConductivity</b> (default = 0 m2, must >= DBL_EPSILON): This sets a lower bound
        on the conductance of the gas opening.  Like with the liquid side, the gas opening
        conductance drops as the bellows approaches a limit, to promote stability.  However unlike
        the liquid side this is not completely shut off, turning the accumulator into a fixed non-zero
        volume tank on the gas side when the bellows becomes rigid at a limit.  This term limits the
        conductance of the gas side opening and allows gas flows in & out of the gas volume.</li>
        <li><b>maxForcePressureRate</b> (default = 0 kPa/s, must > 0, recommend < 30): This value limits
        the rate at which accumulator liquid pressure can ramp during the user's pressure edit.
        Combining too high a value here with a rapid pressure edit can cause model instability.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>initialBellowsPosition</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>liquidFluidInputData</b>: Same as [[GunnsFluidAccum]].</li>
        <li><b>gasFluidInputData</b> (default = NULL, must != NULL): This defines the initial
        fluid state of the gas in the accumulator's gas volume.  Similar to <b>initialFluidState</b> in
        [[GunnsFluidCapacitor]].</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li>Same as [[GunnsFluidAccum]].</li>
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
