<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalSource</h1>
<img src="gunnshow/docs/shapes/GunnsThermalSource.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is a medium to distribute a heat flux across multiple nodes in a thermal network.
It is a <i>variable-port</i> link, meaning the number of ports and nodes the link connects to
can vary by instance, and is defined separately for each instance in the Visio drawing.  The proportion of the
overall flux that is applied to each specific port is given in a flux-distribution-fraction array.</p>
<p>GunnsThermalSource will multiply the demanded flux by a tuning scalar, which can represent how
well a source converts electrical power or solar radiation into thermal heat flux. The resulting
heat flux, with units still in Watts, is then distributed to its nodes in the network.</p>
<p>The GunnsThermalSource can be malfunctioned with a blockage, in which a percentage of the
demanded flux is not transferred to the nodes. The GunnsThermalSource also has an
override function, which will deliver a given value of total flux regardless of other inputs.</p>
<p>The link functions like one or more [[GunnsBasicSource]], each
flowing from Ground into an attached node and sharing a fixed portion of a total heat flux value.
This link serves as the base class for thermal heaters and panels.</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>This is a variable-port link, meaning it can connect to any number 1 or more nodes.
The example picture below shows what connecting to <i>N+1</i> nodes would look like:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsThermalSourceConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>The link must connect to 1 or more nodes.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>tuningScalar</b> (defaults to 1.0): This is a constant scale factor applied to the total
        <b>demandedFlux</b> before it is distributed to the ports.  This can have any value.  This
        value combines with the blockage malfunction but has no effect when the flux override
        malfunction is used.  These malfunctions are described below.</li>
        <li><b>fluxDistributionFractions</b> (defaults to 0, must be a curly-braced set of comma-separated
        values, i.e. {0.9, 0.07, 0.03}, each between (0-1) and all sum to 1.0): This defines what
        fraction of the total link heat flux each port receives, after the total heat flux has been scaled
        by the <b>tuningScalar</b> and blockage malfunction, etc.  GunnsDraw uses your entry as the
        right-hand side of a C++ array initializer, i.e. double fractions[] = <i>{0.9, 0.07, 0.03}</i>
        so your entry must be syntactically correct.  The number of values in the set must match the
        number of ports you have defined by connected nodes.  Fractions are assigned to
        the ports in order, so in this example port 0 receives 90% of the total flux, port 1 receives
        7%, etc.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (defaults to false): This is the initial value of the link's
        blockage malfunction flag.  When the malfunction is active (flag = true), the malfunction
        value scales the total <b>demandedFlux</b> before it is distributed among the ports.</li>
        <li><b>malfBlockageValue</b> (defaults to 0, must be (0-1)): This is the initial scale factor
        applied to the total heat flux when the blockage malfunction is active.</li>
        <li><b>demandedFlux</b> (defaults to 0 (W), must be >= 0): This is the initial value of total
        demanded flux given to the link to distribute to the ports.</li>
        <li><b>malfFluxOverrideFlag</b> (defaults to false): This is the initial value of the link's
        flux override malfunction.  When active (true), the given value is used for the link's total
        demanded flux in lieu of the <b>demandedFlux</b> term.
        This overrides the blockage malfunction when both are active.</li>
        <li><b>malfFluxOverrideValue</b> (default to 0 (W)): This is the initial total heat flux value
        to use for the flux override malfunction.  It can have any value.</li>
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
