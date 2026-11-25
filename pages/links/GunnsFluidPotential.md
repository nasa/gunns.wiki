<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidPotential</h1>
<img src="gunnshow/docs/shapes/GunnsFluidPotential.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This is the simplest pressure source link.  It extends GunnsFluidConductor with the
ability to create an additional pressure difference between the nodes beyond the normal pressure drop
due to flow conductance.  This is the base class for some higher-fidelity pump & fan links.  
The total link pressure rise from input to exit <i>dp</i> is the sum of the ideal pressure source <i>p_source</i>
and the pressure drop due to flow conductivity (see [[GunnsFluidConductor]]) as:</p>
<p><div align=center>dp = p_source - (w / G)^2 / rho_avg,</div></p>
<p>so it is important to keep in mind that there is always some pressure drop from the ideal source pressure
whenever there is flow through the link. Like the conductor this link models isentropic expansion,
but does not model any other thermal effects and does not modify the mixture of the fluid passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsFluidConductor.  This picture shows the various
ways fluid potentials can be used.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidPotentialConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        <li>It's always a good idea to keep 2 spare links in fluid networks as a tuning & debugging aid.</i>
        <li>Use this link in lieu of more complicated pump & fan links when you need a very simple idealized
        pump/fan without pump performance curves, affinity laws, spin speed, power & torque, heat transfer, etc.</li>
        <li>As with normal conductors, try to combine conductors and GunnsFluidPotentials in series
        into a single GunnsFluidPotential whenever possible to reduce network node count.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].
        In addition, the pressure source has no effect if conductivity is zero.
        An "ideal" pressure source can be modeled by setting conductivity to 1.0E+15. Ducted fans & pumps
        are typically merged with some of their inlet & exit pipe section to reduce node count, which
        is reflected in this conductivity term.</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>sourcePressure</b> (default = 0.0 (kPa), and non-zero magnitudes should be kept between E-15 and E+15):
        This is the initial ideal source pressure value. Positive values create a pressure rise from port 0
        to port 1, and negative values create a pressure drop from port 0 to port 1.</li>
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
