<!DOCTYPE html>
<html>
<body>

<h1>GunnsBasicFlowController</h1>
<img src="gunnshow/docs/shapes/GunnsBasicFlowController.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsBasicConductor]] with the ability
to control a constant flux (electrical current or thermal heat flux) through the conductor.  It
modulates its internal conductance <i>G</i> according to:</p>
<p><div align=center>G = I / V,</div></p>
<p>where <i>I</i> is the desired flux (current) and <i>V</i> is the potential (voltage) drop across
the link. As the potential drops, the link increases <i>G</i> to maintain the constant <i>I</i>, and
so on. The link is configured with a maximum conductance that the device can reach, which helps
network stability and avoids dividing by zero when the potential drop is very small.</p>
<p>The link has options for how it handles flow in the reverse direction. As with all conductors,
flow can only go from higher to lower potential. As shown in the diagram below, forward flow is
defined in the direction from the link's Port 0 ("inlet") to Port 1 ("exit").  Forward flow is always
controlled as described above.  For reverse flow, the link can be configured to either control it in
the same manner as forward flow, or to block it altogether.  Bocking reverse flow would be
equivalent to placing a diode in the forward direction, so this saves you from having to add a
separate diode link in series.</p>
<p>The link can be configured to operate in either "linear" or "non-linear" network modes. More info
on this in the <b>nonLinear</b> configuration data description below.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as [[GunnsBasicConductor]].
The picture below shows how it is typically used:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsBasicFlowControllerConnections.png" alt="default_img"></div>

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
        <li><b>defaultConductivity</b>: Same as [[GunnsBasicConductor]].
        This sets the maximum conductance the link can reach when it is controlling current.  It is
        the maximum <i>G</i> in <i>G = I/V</i>.</li>
        <li><b>nonLinear</b> (default = false): This sets whether the link acts like a linear
        <i>(false)</i> or non-linear <i>(true)</i> link.  Typically you will want to use non-linear
        for electrical networks and linear for thermal networks. Non-linear allows the link to keep
        adjusting its conductance <i>G</i> during every minor step in the non-linear network's minor
        step loop, so that the link's conductance and flow will converge to the desired flow as the
        network converges to its solution during every major step. In other words, the flow appears
        to instantly control to the desired value. Linear networks cause a slower, more observable
        convergence to the desired flow rate over several network major steps.</li>
        <li><b>enableReverseControl</b> (default = false): This sets whether the link controls
        <i>(true)</i> or blocks <i>(false)</i> flow in the reverse direction.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsBasicConductor]].
        This malfunction combines with the flux override malfunction described below, and further
        reduces the actual flux through the link.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsBasicConductor]].</li>
        <li><b>malfFluxFlag</b> (default = false): This sets the initial active <i>(true)</i> or
        inactive <i>(false)</i> state of the link's flux override malfunction.  When active, the
        link controls to the malfunction rate value instead of the normal rate command input.</li>
        <li><b>malfFluxValue</b> (default = 0.0): This initializes the flow rate value for the
        malfunction.</li>
        <li><b>fluxCommand</b> (default = 0.0): This initializes the desired flow rate value for
        link to control to.  Positive or negative value can be given, but the link always uses its
        absolute value and flow can only go in the direction from higher to lower potential.</li>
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
