<!DOCTYPE html>
<html>
<body>

<h1>GunnsElectricalResistor</h1>
<img src="gunnshow/docs/shapes/GunnsElectricalResistor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsBasicConductor]] with attributes
more specific to an actual electrial resistor device.  It is configured with a resistance term 
rather than a conductance, and produces a waste heat for output to a thermal aspect that is some
configurable fraction of the actual power loss through the conductor.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as GunnsBasicConductor.</p>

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
        <li><b>resistance</b> (default = 0.0 (ohm), must be >= DBL_EPSILON and in general you should limit non-zero values
        to be between 1.0E-15 and 1.0E+15): This is the minimum resistance the link takes when it is
        not blocked.  The inverse of this resistance becomes the base conductor class's <b>defaultConductivity</b>.
        The blockage malfunction (described below) further reduces the effective
        conductivity used in the flow equation from this maximum conductivity.</li>
        <li><b>electricalEfficiency</b> (default = 0.0, must be (FLT_EPSILON-(1-FLT_EPSILON))): This
        sets the electrical efficiency of the resistor.  The waste heat produced for output to a
        thermal aspect is the total power dissipated in the resistor (the "ohmic" loss) multiplied by
        (1 - this efficiency).  This would be useful for modeling some fraction of the power loss
        being converted into the visible light spectrum or other forms of energy that we don't want
        to model as heat in the thermal aspect.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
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
