<!DOCTYPE html>
<html>
<body>

<h1>GunnsResistorPowerFunction</h1>
<img src="gunnshow/docs/shapes/GunnsResistorPowerFunction.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is similar to [[GunnsBasicConductor]] except that
it adds an exponent <i>X</i> on the flow (current) <i>I</i>.  Written in terms of Ohm's Law (where
X would be 1):</p>
<p><div align=center>V = R&middot;I<sup>X</sup>,</div></p>
<p>This is the form of a <a href = "https://en.wikipedia.org/wiki/Power_function">power function</a>;
hence the link's class name.  In generic GUNNS terms, this takes the form:</p>
<p><div align=center>w = (dp / R)<sup>1/X</sup>,</div></p>
<p>where <i>w</i> is generic flow, <i>dp</i> is generic potential difference across the link, and 
<i>R</i> is the link's resistance to flow.</p>
<p>With X = 2, this implements
<a href = "https://en.wikipedia.org/wiki/Bernoulli's_principle">Bernoulli's principle</a> for
volumetric fluid flow in a basic network:</p>  
<p><div align=center>dP = K&middot;Q<sup>2</sup>,</div></p>
<p>where <i>dP</i> is fluid delta-pressure (Pa), <i>K</i> is flow resistance (kg/m7) or (Pa/s2/m6),
<i>Q</i> is volumetric flow rate (m3/s).  In the network, generic potential is pressure, flux is
volumetric flow, and 
<a href = "https://en.wikipedia.org/wiki/Kirchhoff's_circuit_laws#Kirchhoff.27s_current_law_.28KCL.29">
KCL</a> requires that net volume flow at a node is zero.  Fluid properties are not considered.  This
allows for simple analysis of an incompressible fluid circuit in a basic network as an equivalent
electrical circuit, without the overhead of using a full-blown fluid network and realistic fluid
properties.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link can be placed in a network in the exact same ways as the
[[GunnsBasicConductor]].</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>resistance</b> (default = 0.0, must be > 0 and in general you should limit non-zero
        values to be between 1.0E-15 and 1.0E+15): This is the minimum flow resistance the link takes
        when it is not blocked. The blockage malfunction (described below) further reduces the
        effective conductance <i>(1/R)</i> used in the flow equation.</li>
        <li><b>exponent</b> (default = 0.0, must be > 0.001 or < -0.001): This sets the exponent
        <i>X</i> of the power function, described above.</li>
        <li><b>useTangentLine</b> (default = false): We recommend always using <i>false</i> here.
        Refer to code comments for an explanation of the <i>true</i> option.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction
        activation flag.  This malfunction reduces the effective conductance <i>(1/R)</i> of the
        link.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage malfunction activation value.
        A value of 0.0 is the same as no blockage at all, and 1.0 completely blocks all flow and isolates the port
        nodes from each other (although parallel flow paths still apply).  For electrical networks,
        a blockage of 1.0 is an open-circuit.</li>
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
