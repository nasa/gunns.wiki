<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalRadiation</h1>
<img src="gunnshow/docs/shapes/GunnsThermalRadiation.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsBasicConductor]] and models
<a href = "http://en.wikipedia.org/wiki/Thermal_radiation#Radiative_heat_transfer">radiative
heat transfer</a>  between two nodes.  Heat flux between the two nodes, with temperatures <i>T0</i> and <i>T1</i>,
is:
<p><div align=center>Q = Emissivity * Stefan-Boltzmann Constant * Effective Area * View Scalar * (T0^4 - T1^4)</div></p>
<p>The product of <i>Emissivity * Stefan-Boltzmann Constant * Effective Area</i> is the link conductance,
which the user provides as configuration data.  The <i>View Scalar</i> is given an initial value as input 
data and can be changed in run-time as the radiating surfaces are hidden from or exposed to each other
due to rotations or intervening objects, etc.  These terms are described in further detail below.</p>
<p>Two bodies radiating between each other via this link causes their temperatures to tend to approach
each other, just like with a basic conductor, except the heat flux is a function of the 4th power
of their temperatures.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>Thermal radiation links can be connected in the same ways that a 
[[GunnsBasicConductor]] can.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Apart from heat flux being to the 4th power of temperature, this links acts just like the
        regular [[GunnsBasicConductor]] and can be connected
        and combined in the same ways.</li>
        <li>One link represents one radiative path between two surfaces, with one surface on each node's
        lump mass.  There is no limit to how many radiation links can attach to a node.  Multiple links
        on a node may represent the same physical surface, or multiple surfaces.  The same physical
        surface can have multiple radiative paths to other nodes, and even multiple paths to the same
        node.</li>
        <li>The ground node represents empty space, so connecting one port to Ground models the other
        port node's surface radiating to empty space.</li>
        <li>Note that this link only models a portion of a surface's total radiated heat - just the
        portion exchanged with the other facing surface.  Unless the facing surface covers 100% of this
        surface's field of view, a complete model of the radiated heat from this surface requires 
        other thermal radiation links to model the radiation between the other visible surfaces, and
        one thermal radiation link connected to ground to model the radiation to free space.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductivity</b> (default = 0.0 (W/K4), must be >= 0 and in general you should limit non-zero values
        to be between 1.0E-15 and 1.0E+15): This is the product, which you must calculate
        and enter here, of 3 terms:
            <ul>
            <li><a href = "http://en.wikipedia.org/wiki/Emissivity">Emissivity</a>: a unitless property
            of the surface materials, it should have a value between (0-1).</li>
            <li><a href = "http://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_constant">Stefan-Boltzman Constant</a>:
            always use the SI value of 5.670373E-8 (W/m2/K4).</li>
            <li>Effective Area: this is the projected area in (m2) between the two surfaces at the given
            initial <b>viewScalar</b>.</li>
            </ul>
        The blockage malfunction and <b>viewScalar</b> (described below) further reduce the effective
        conductivity used in the flux equation from this default value.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction activation flag.
        This malfunction reduces the effective conductivity from the <b>defaultConductivity</b> value.
        </li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage malfunction activation value.
        A value of 0.0 is the same as no blockage at all, and 1.0 completely blocks all flux and isolates the port
        nodes from each other (although parallel flow paths still apply).  A blockage of 1.0 represents
        complete shading between the two surfaces.</li>
        <li><b><a href = "http://en.wikipedia.org/wiki/View_factor">viewScalar</a></b> (default = 1.0):
        this is the initial value of the unitless parameter, also called "view factor".
        A value of 0.0 creates full shading between the two surfaces, the same as a blockage malfunction
        value of 1.0.</li>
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
