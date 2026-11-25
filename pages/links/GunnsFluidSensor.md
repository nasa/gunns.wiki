<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSensor</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSensor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidConductor]] with extra data attributes for output to sensor models:
<ul>
<li><i>mTemperature</i> (K) that stores the temperature of the Port 0 node contents.</li>
<li><i>mPressure</i> (kPa) that stores the absolute pressure of the Port 0 node contents.</li>
<li><i>mDeltaPressure</i> (kPa) that stores the difference in pressure between the Port 0 and Port 1 node contents.</li>
<li><i>mPartialPressure</i> (kPa), and array that stores the constituent partial pressures of the Port 0 node contents.</li>
<li><i>mMassFlowRate</i> (kg/s) that stores the mass flow rate from Port 0 to Port 1.</li>
<li><i>mVolumetricFlowRate</i> (m3/s) that stores the true volumetric flow rate from Port 0 to Port 1.</li>
</ul>
<p>The link does not modify the mixture of the fluid passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The GunnsFluidSensor can be hooked up to nodes in exactly the same ways that regular fluid conductors can.
Typical uses of the sensor link are shown below.  The default text label of the shape is a "P", but this can
be changed in the <b>TypeLabel</b> shape data.  This can be used to document to the user what parameters are being sent to the sensor models.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidSensorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        <li>Port 1 is optional.  If not drawn, GunnsDraw will automatically connect Port 1 to the Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        <li><font color="red">Note:</font> remember that this link is a conductor and will flow between
        the nodes if <b>maxConductivity</b> is not zero!  In some applications like absolute pressure
        & temperature sensors, you'll want zero flow through the link.</li>
        <li>For all pressure parameters, always have some non-zero volume on the nodes being measured.
        This is because non-capacitive nodes can sometimes have their pressures go undefined.
        This volume can be very small (> DBL_EPSILON) if need be.</li>
        <li>Absolute pressure and temperature sensors only look at the Port 0 node, so Port 1 is typically
        attached to Ground.  In this case, make sure to set the <b>maxConductivity</b> term to zero
        to avoid leaking flow between the nodes.  Sometimes it is desirable to have a small non-zero
        conductivity to simulate a broken or leaky diaphram in a delta-pressure sensor, etc.</li>
        <li>Delta- and gauge- pressure sensors need to measure the difference between two nodes, so
        Port 1 is usually attached to a non-Ground node.  The link's <i>mDeltaPressure</i> parameter measures
        the Port 0 pressure minus the Port 1 pressure, so it is used for reporting gauge pressure.
        The link's <i>mPressure</i> term measures the absolute pressure of the Port 0 node, regardless
        of whether Port 1 is connected to Ground or any other node.</li>
        <li>The mass and volumetric flow rate parameters only work if there is flow through the link,
        so for these applications, arrange the link in series with the flow to be measured and an
        appropriately tuned <b>maxConductivity</b>. As with other fluid conductors, try to merge
        multiple conductors in series into this link to reduce the network node count.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].
        Note that in some applications you'll want to set this to zero to avoid flow leaking through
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
