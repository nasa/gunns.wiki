<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidHxDynHtc</h1>
<img width="692" height="159" alt="GunnsFluidHxDynHtc" src="https://github.com/user-attachments/assets/a67ed7e0-ddd2-4f2a-9c57-c1ae435c98fa" />

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidHeatExchanger]] with variable heat exchanger segement Heat Transfer Coefficient (HTC) dependent on: 
<ul>
<li>Degredation factor (set via mMalfSegDegradeFlag[segNum] and mMalfSegDegradeValue[segNum])
<li>0-th order coefficient (W/K) </li>
<li>1-st order coeffiecient (W*s/K/kg)</li>
<li>Mass flow rate exponent (--)</li>
<li>Mass flow rate (kg/s)</li>
</ul>
In the equation:
<p><div align=center>HTC = 0 < degredation * (Coeff0 + Coeff1*mass_flow_rate^Exponent) < Limit</div></p>
<p>
where the upper limit is a configurable parameter. Note that the equation above is used to calculate each segements HTC. Similar to the [[GunnsFluidHeatExchanger]], the configuration parameters (discussed below) are for the overal heat exchanger performance. Therefore, the configuration parameters are divded by the number of segments when calculating each segements dynamic HTC.
</p>
<p>The mass flow rate of the link is affected by the conductance, which is a configurable parameter the base Heat Exchanger class. Also, the degredation factor is set via the malfunction of the link and therefore is not a function of the life of the heat exchanger (time dependent). The link does not modify the mixture of the fluid passing through it.  Also note that this HX
does not model condensation or the assocated extra heat of phase change.  This is particularly
important for air heat exchangers - this link will not model condensation of water vapor through a
cold HX.  For heat exchangers where condensation needs to be modeled, use the
[[GunnsFluidCondensingHxSeparator]] instead.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The GunnsFluidHxDynHtc can be hooked up to nodes in exactly the same ways that regular fluid conductors can and at its interface is functionally equivalent to the [[GunnsFluidHeatExchanger]]. It is not required that both fluid aspects interfacing with the thermal aspect between them utilize the dynamic HTC HX link. However, it is recommended to make use of the fideltiy increase by using this link over its base class.

<p><b>Addtional Class definitions:</b></p>

<p>The <b>GunnsFluidHxDynHtc</b> also defines a new class called <b>GunnsFluidHxDynHtcSegment</b> which has the below members:</p>
<p><ul>
<li><b>mCoeff0</b> (W/K): 0-th order coefficient.</li>
<li><b>mCoeff1</b> (W*s/K/kg): 1-st order coefficient.</li>
<li><b>mExponent</b> (--): Mass flow rate exponent.</li>
<li><b>mLimit</b> (W/K): HTC upper limit.</li>
</ul>
It also contains a default constructor that sets all memebers to 0.0 and an update fuction that return that segments dynamic HTC value dependent on mass flow rate and a degredation value. An instance of this class is instantiated for every segment of the HX during initialization. More importantly, it is the class definition used for the <b>mSegsHtc</b> vector that can override segment configuration data (discussed below).
</p>
<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidHeatExchanger]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].
        Note that this isentropic expansion happens <i>before</i> the convection heat transfer is
        calculated, and the inlet temperature to the heat convection is already chilled by this effect.</li>
        <li><b>numSegs:</b> (default = 0, must be > 0): This is the number of segments used in this
        heat exchanger link.  See [[GunnsFluidHeatExchanger]] for more details.</li>
        <li><b>htcCoeff0</b> (default = 0 (W/K)): Similar to the heatTransferCoefficient in the [[GunnsFluidHeatExchanger]], this is the O-th order term in the HTC equation for the overall HX link. Each individual segements calculated HTC uses this term divided by <b>numSegs</b> to determine that segments individual contribution to overall heat transfer.  </li>
        <li><b>htcCoeff1</b> (default = 0 (W*s/K/kg)): The 1-st order term in the HTC equation, also divded by <b>numSegs</b> for each segment. </li>
        <li><b>htcExponent</b> (default=0, must be >= 0.05 and <= 20.0): The exponent term for the mass flow rate in the dynamic HTC equation. As opposed to the other configuration terms, this is not divided by <b>numSegs</b> as it shapes the HTC function and therefore is the same for all segments.</li>
        <li><b>htcLimit</b> (default = 0, must be > FLT_EPSILON for all segments, therfore must be > FLT_EPSILON*<b>numSegs</b>): The upper limit of the overall HTC for the heat exchanger. Every segements HTC is compared to <b>htcLimit</b> / <b>numSegs</b> to ensure that the computed HTC is not unbounded. Therefore, the value that this limit is set to should account for it being divided evenly among each segement.</li>
        </ul>

The GunnsFluidHxDynHtc <b>configData</b> also contains a vector called <b>mSegsHtc</b> made up of <b>GunnsFluidHxDynHtcSegement</b> objects (see above). This vector can be used to set the HTC equation parameters on a by-segment basis. This allows the user to configure the segments uniquely as opposed to the default behavior of each parameter from the configuration above being divided by <b>numSegs</b> and applied to each segment equally. Use of this configuration method will override the above configuration parameters so it is up to the user to ensure overally HX performance when using this method.</p>
<p>Use of this vector requires that the vector be a size of <b>numSegs</b> and that all segements are configured. Otherwise, a segmentation fault will occur or a segment will remain unconfigured. An example would be an HX with 4 segments but a <b>mSegHtc</b> vector with only 3 objects defined would result in an out-of-bounds access exception on the vector. </p>
<p>Another example is a vector of size 4 but only 3 defined segment configuration datasets. The 4th segment would then be initialized with the default configuration data (all 0.0) and therefore initialization errors.
</p>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>initialSegmentTemperature</b> (default = 0.0 (K), must be >= FLT_EPSILON): This is the initial
        wall temperature of all segments in the HX link.  There is no capability to differ the initial
        temperature for each segment.  However, note that the segment wall temperatures are almost
        always driven by their thermal aspects, and those thermal aspect temperatures can be initialized
        to different values.  The initialSegmentTemperature term's main purpose is to provide some
        wall temperature when thermal aspects are not used.</li>
        </ul>

Note that while the <b>GunnsFluidHxDynHtc</b> link inherits the <b>GunnsFluidHeatExchanger</b> link Input Data, the <b>heatTransferCoefficient</b> term is not listed here. That is because this class leverages an equation to recalculate the HTC at each step and therefore setting a static, overall HTC using input data would be unnecessary and redundant.
<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Wall Temperature-Heat Flux Instability:</b> Fluid-to-Fluid heat exchangers typically
        have a very thin plate of metal between the fluid layers to maximize the heat transfer and
        reduce the thermal lag in response to changing inlet conditions. We represent that metal layer
        as the thermal aspect for the segment (as in Examples 3-5 above). This metal, being thin,
        would realistically have a very small thermal capacity, which is an important configuration
        data of the thermal capacitor. However, if this thermal capacity is too small compared to the
        heat fluxes we place on it, the system can go unstable and the temperature of the thermal
        aspect can oscillate wildly.  Some tips to avoid this:
                <ul>
                <li>Making the capacitance of the thermal aspect large enough.
                The <a href = "../../../aspects/fluid/tuning/Gunns_HX_Tuning_Helper.xlsx">gunns/aspects/fluid/tuning/Gunns_HX_Tuning_Helper.xlsx</a>
                Spreadsheet estimates a safe value for the 4-segment counter-flow HX setup.</li>
                <li>Make sure to update the HX dummy thermal network at the same rate as your fluid
                networks, and the simbus read/writes too.</li>
                </ul></li>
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
