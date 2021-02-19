<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalPotential</h1>
<img src="gunnshow/docs/shapes/GunnsThermalPotential.png" alt="default_img">

<h3><u>Background</u></h3>
<p>The basic function of this link is to apply a constant potential (temperature) to a node in a
thermal network.  It is analogous to a voltage source in an electrical network.  This extends
[[GunnsBasicPotential]]
by keeping track of the total heat flux into the attached node from the rest of the network.</p>
<p>The link is always connected between the ground node and the node whose temperature is to be controlled.
The total link temperature rise from input (absolute zero) to exit <i>T</i> is the sum of the ideal potential source <i>p_source</i>
and the temperature drop due to flow <i>q</i> through its conductance <i>G</i> as:</p>
<p><div align=center>T = p_source - w / G,</div></p>
<p>so it is important to keep in mind that there is always some temperature drop from the ideal source
temperature whenever there is flow through the link.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has special connection rules that differ from GunnsBasicConductor and other types of
potential source links.  This picture shows the way thermal potentials can be used.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsThermalPotentialConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to the Ground node. This port is optional. If not drawn, GunnsDraw will automatically connect it to the Ground node.</li>
        <li>Port 1 must connect to a non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductivity</b>: Same as [[GunnsBasicConductor]].
        In addition, the temperature source has no effect if conductivity is zero.
        An "ideal" temperature source can be modeled by setting conductivity to 1.0E+15. Some applications
        of this link, such as the [[GunnsFluidSublimator]]
        thermal aspect use a non-ideal conductance value to get variance in the node from the ideal
        temperature value.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>sourcePotential</b> (default = 0.0 (K), and non-zero magnitudes should be kept between E-15 and E+15):
        This is the initial ideal source temperature value, <i>p_source</i>. Positive values create a temperature rise from port 0
        to port 1, and negative values create a temperature drop from port 0 to port 1.  Since port 0
        must always connect to ground, which has temperature of 0 K (absolute zero), it is possible 
        to create negative temperatures in your network with this link.  Not sure why you'd want to though!</li>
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
