<!DOCTYPE html>
<html>
<body>

<h1>GunnsBasicConductor</h1>
<img src="gunnshow/docs/shapes/GunnsBasicConductor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is the simplest conductor used in thermal and electrical networks and is the base class
for some other conductors such as thermal radiations and constant power loads, etc.  The link flows
<i>w</i> in proportion to the node delta-potential <i>dp</i>
as:</p>
<p><div align=center>w = G * dp,</div></p>
<p>where <i>G</i> is the link's conductance.  This is implements
<a href = "http://en.wikipedia.org/wiki/Ohm%27s_law">Ohm's Law</a> for electrical networks:</p>
<p><div align=center>I = V/R,</div></p>
<p>since resistance <i>R</i> is the inverse of conductance <i>G</i>, and in electrical networks,
potential is voltage <i>V</i> and flux is current <i>I</i>.</p>
<p>This also implements
<a href = "http://en.wikipedia.org/wiki/Convective_heat_transfer#Newton.27s_law_of_cooling">
Newton's Cooling Law</a> for thermal networks:</p>
<p><div align=center>q = h * dT,</div></p>
<p>where <i>h</i> is thermal conductance, since in thermal networks flux is heat flux <i>q</i> and
potential is temperature <i>T</i>.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This picture shows the various ways fluid conductors can be connected to nodes, and one way they can't.
Putting both ports on Ground is a good way to store spare links.  We're reusing the picture from
fluid conductors as they have the same rules:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidConductorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>In general, try to combine conductors in series into a single conductor whenever possible.
        This reduces the network node count, which can save a lot of CPU.  Conductors in series combine
        the same way as resistors in parallel.  For example, two conductances G_1 and G_2 in series
        can be represented as one conductance G_total as:</p>
        <p><div align=center>G_total = 1 / ( 1/G_1 + 1/G_2 ), (series conductors)</div></p>
        <p>Similarly, conductors in parallel combine the same way as resistors in series, as:</p>
        <p><div align=center>G_total = G_1 + G_2, (parallel conductors)</div></p>
        <p>These relationships can help you merge series conductors and keep the performance of the
        overall chain the same.</p></li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductivity</b> (default = 0.0, must be >= 0 and in general you should limit non-zero values
        to be between 1.0E-15 and 1.0E+15): This is the maximum conductivity the link takes when it is
        not blocked. For electrical networks, this has units of (1/ohm), and for thermal networks, (W/K).
        The blockage malfunction (described below) further reduces the effective
        conductivity used in the flow equation from this maximum conductivity.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction activation flag.
        This malfunction reduces the effective conductivity from the <b>defaultConductivity</b> value.
        </li>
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
