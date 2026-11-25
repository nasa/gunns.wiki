<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidLiquidWaterSensor</h1>
<img src="gunnshow/docs/shapes/GunnsFluidLiquidWaterSensor.png" alt="default_img">

<p>This link extends [[GunnsFluidConductor]] with extra data
attributes for output to sensor models:
<ul>
<li>A relative humidity value that stores the fractional RH (1.0 = 100% relative humidity)
of the Port 0 node contents.</li>
<li>A "liquid present" flag indicating whether water vapor can condense in the Port 0 node gas mixture (RH >= 1.0).</li>
</ul>
<p>The link does not modify the mixture of the fluid passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The GunnsFluidSensor can be hooked up to nodes in exactly the same ways that regular fluid conductors can.
However, this link only measures the Port 0 node so Port 1 is usually attached to Ground with
<b>maxConductivity</b> configured to zero to avoid leaking through the link.  The typical configuration
is shown here:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidLiquidWaterSensorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        <li>Port 1 is optional in GunnsDraw.  If not drawn, like shown in the example above, GunnsDraw will automatically connect it to the Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        <li>This link is only useful when connected to gas nodes.</li>
        <li><font color="red">Note:</font> remember that this link is a conductor and will flow between
        the nodes if <b>maxConductivity</b> is not zero!  In most applications you'll want zero flow through the link.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].
        Note that in most applications you'll want to set this to zero to avoid flow leaking through
        the sensor link.</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]]</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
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
