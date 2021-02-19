<!DOCTYPE html>
<html>
<body>

<h1>DiodeElect</h1>
<img src="gunnshow/docs/shapes/DiodeElect.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is a simple model of an electrical diode, which is a conductor that allows current in
a forward direction but opposes current in the reverse direction.  The link defines forward current
from Port 0 to Port 1.  When there is a forward voltage or "bias", i.e. Port 0 voltage is higher
than Port 1 voltage, the diode has a high condutance.  When there is a reverse bias, i.e. Port 0
has lower voltage than Port 1, then the diode switches to a low conductance, thus limiting reverse
current.  The forward and reverse conductances are configurable.  However the voltage at which the
bias switches is not -- it always switches at zero volts.</p>


<h3><u>How To Use in Gunnshow</u></h3>
<p>The DiodeElect link can be attached to nodes in the same ways that a 
[[GunnsBasicConductor]] can.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>diodeReverseResistance</b> (default = 1.0e8 (ohm), must be > 0 and in general you should
        limit non-zero values to be between 1.0E-15 and 1.0E+15): This is the resistance link takes
        when it is reverse-biased.</li>
        <li><b>diodeForwardResistance</b> (default = 0.01 (ohm), must be > 0 and <= 
        <b>diodeReverseResistance</b>): This is the resistance link takes when it is forward-biased.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction
        activation flag.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage
        malfunction activation value. A value of 0.0 is the same as no blockage at all, and 1.0 is
        an open-circuit -- it completely blocks all current and isolates the port nodes from each other
        (although parallel flow paths still apply).</li>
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
