<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidFireSource</h1>
<img src="gunnshow/docs/shapes/GunnsFluidFireSource.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is an efficient way to model a basic fire that affects both the temperature and atmospheric content of the
node that it is connected to.</p>
<p>This link models a fire by adding heat, CO2, H2O and optional trace compounds, and removing O2
from the node.  The fire is controlled by a desired heat output, and the fluid and
trace compound flow rates are proportional to the active fire heat rate.  The fire can automatically
extinguish when the node partial pressure of O2 drops below a configurable value.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has one port that must be attached to a gas phase node,
such as a atmospheric volume. Connection to any other phase node will result in an initialization error.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Must be connected to a gas phase node.</li>
        <li>Fluid types GUNNS_O2, GUNNS_H2O, and GUNNS_CO2 must all be present in the network.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>The sum of <b>mFireCO2ProductRate</b> and <b>mFireH2OProductRate</b> 
        should be greater than <b>mFireO2ConsumpRate</b>. Otherwise, any configured trace
        compounds fire products will not flow into the node properly.</li>
        <li>Take care to provide sufficient volume in the attached or nearby nodes to recieve the
        fluid products, otherwise instabilities can result.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>fireO2ConsumpRate</b> (default = 0.0 (kg/J)): This determines the oxygen mass flow
        rate per unit of <b>malfFireHeat</b>. Positive values indicate a flow
        of oxygen out of the node. If trace compounds are used (see below), then this value should
        be lower than the sum of <b>fireCO2ProductRate</b> and <b>fireH2OProductRate</b>. Otherwise,
        the trace compounds will not work properly.</li>
        <li><b>fireCO2ProductRate</b> (default = 0.0 (kg/J)): This determines the carbon dioxide mass flow 
        rate per unit of <b>malfFireHeat</b>. Positive values indicate a flow
        of carbon dioxide into the node.</li>
        <li><b>fireH2OProductRate</b> (default = 0.0 (kg/J)): This determines the water vapor mass flow 
        rate per unit of <b>malfFireHeat</b>. Positive values indicate a 
        flow of water vapor into the node.</li>
        <li><b>fireMinReqO2</b> (default = 0.0 (kPa)): The minimum partial pressure of O2 required for 
        the fire to continue to burn. The model will automatically disable the malfunction when the
        node partial pressure of O2 drops below this value. A typical example value for fires is 10.34 kPa.
        To disable this feature, leave this value zero.</li>
        <li><b>mFireTraceCompoundRates</b> (Trick Input File only): The production rates (kg/J) of trace compounds 
        per unit of <b>malfFireHeat</b>. This is optional. The default value is null,
        which produces no trace compounds in the fire. If trace compounds are desired, use the Trick
        Input File to override this term to point to your array of desired rates, noting the following
        rules:
        	<ul>
        	<li>Create an array of doubles in the input file and set the trace compound production
        	rates in the array.</li>
        	<li>The order of the values in the array match the order of the trace compounds in the network.</li>
            <li>The number of elements in the array must equal the number of trace compounds in the network.</li>
            <li>Set the link's <i>mFireTraceCompoundRates</i> member, noting the following syntax, where <i>rates</i> is 
            your input file array of trace compound production rates:
	            <ul><li><i> simObject.network.netConfig.linkName.mFireTraceCompoundsRates = rates</i></li></ul>
            </ul>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction
        activation flag.  This malfunction reduces the fire malfunciton's actual flow rates to/from
        the node.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage
        malfunction activation value. A value of 0.0 is the same as no blockage at all, and 1.0
        completely blocks all flows.</li>
        <li><b>malfFireFlag</b> (default = false): Initial state of the fire malfunction activation
        flag.</li>
        <li><b>malfFireHeat</b> (default = 0.0 (W), and non-zero magnitudes should be kept between
        E-15 and E+15): Initial state of the fire malfunction heat value.  This is the heat added to
        the node, and what scales all fluid rates, when the fire is active.</li>
        </ul>

<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Pressure Stability:</b> This link is susceptible to the same stability problems in a
        network as the fluid source link.  See the description of this problem in
        [[GunnsFluidSource]].</li>
        <li><b>Temperature Instability:</b> This link is susceptible to the same stability problems
        in a network as the fluid heater link.  See the description of this problem in
        [[GunnsFluidHeater]].</li>
        <li><b>Reversal of Trace Compounds Direction:</b> Due to a limitation of GUNNS fluid and trace
        compounds flow transport, the direction of trace compounds flow will
        reverse if the fire's O2 consumption rate nears or exceeds the total H2O & CO2 production
        rate.  There is not yet a reliable workaround.</li> 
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
