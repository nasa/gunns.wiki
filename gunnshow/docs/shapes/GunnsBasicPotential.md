<!DOCTYPE html>
<html>
<body>

<h1>GunnsBasicPotential</h1>
<img src="gunnshow/docs/shapes/GunnsBasicPotential.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This is the simplest potential source link for basic networks.  It extends
[[GunnsBasicConductor]] with the ability to create an additional
potential difference between the nodes beyond the normal potential drop due to flow conductance.
This potential is voltage in electrical networks or temperature in thermal networks.
The total link potential rise from input to exit <i>dp</i> is the sum of the ideal potential source
<i>p_source</i> and the potential drop due to flow conductivity (see
[[GunnsBasicConductor]]) as:</p>
<p><div align=center>dp = p_source - (w / G),</div></p>
<p>so it is important to keep in mind that there is always some potential drop from the ideal source
potential whenever there is flow through the link.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsBasicConductor.  Port 0 of the link is the
negative terminal, and Port 1 is the positive terminal.  Note, however that GunnsDraw doesn't force you to connect
Port 0 and 1 to their corresponding '+' and '-' graphics, so flip or rotate the shape as needed to avoid confusion.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        <li>It's always a good idea to keep 2 spare links in basic networks as a tuning & debugging aid.</i>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductivity</b>: Same as [[GunnsBasicConductor]].
        In addition, the potential source has no effect if conductivity is zero.
        An "ideal" potential source can be modeled by setting conductivity to 1.0E+10.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>sourcePotential</b> (default = 0.0 (--), and non-zero magnitudes should be kept between E-15 and E+15):
        This is the initial ideal source potential value, <i>p_source</i>. Positive values create a
        potential rise from port 0 to port 1, and negative values create a potential drop from port 0
        to port 1.  It is possible to create negative potentials in your network with this link.</li>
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
