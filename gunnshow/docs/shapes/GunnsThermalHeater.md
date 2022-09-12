<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalHeater</h1>
<img src="gunnshow/docs/shapes/GunnsThermalHeater.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsThermalSource]] and is used to model
the thermal aspect of an electrical heater, distributing heat to multiple nodes.  It is almost
identical to the thermal source link.  The only difference is it adds an "mPowerElectrical" term as its input
from an electrical model, and its internal demanded flux term is set equal to the input electrical power term.</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>This is a variable port link like [[GunnsThermalSource]], and is connected to nodes in the same way. The
following illustrates how we typically set up and connect the various aspects for a model of an electrical heater:</p>

<img src="gunnshow/docs/shapes/GunnsThermalHeaterAspect.png" alt="default_img">

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsThermalSource]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsThermalSource]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>tuningScalar</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>fluxDistributionFractions</b>: Same as [[GunnsThermalSource]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>demandedFlux</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfFluxOverrideFlag</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfFluxOverrideValue</b>: Same as [[GunnsThermalSource]].</li>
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
