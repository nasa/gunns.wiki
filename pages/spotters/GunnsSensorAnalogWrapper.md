<!DOCTYPE html>
<html>
<body>

<h1>GunnsSensorAnalogWrapper</h1>
<img src="gunnshow/docs/shapes/Spotter.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This is GUNNS spotter that wraps a generic analog sensor model, for inclusion in GUNNS network.
This is similar to the [[SensorAnalog]] shape, except that whereas
SensorAnalog drops a sensor model directly into the network, this class wraps it in a network
spotter.  This gives a key benefit over the un-wrapped SensorAnalog:</p>
    <ul>
    <li>This sensor and the SensorAnalog sensor can both be updated by a call from another model,
    such as a network link providing its truth input and getting its sensed output, etc.  However
    unlike SensorAnalog, this sensor can also be automatically updated by the network itself, either
    before or after the network solution.  Certain links will take advantage of this feature.</li>
    </ul>

<p>As a spotter, this is not an actual GUNNS link, but it may be referred to by other objects in the
network. In particular, some electrical links use these sensors in their trip logic, so this spotter
is common in electrical networks.</p>
<p>The wrapped sensor is identical to the SensorAnalog sensor: it takes a 'truth' input and adds
sensor-type effects to model a sensor output.</p>


<h3><u>How To Use in Gunnshow</u></h3>
<p>Because this isn't a link it doesn't have ports or associated port connection rules, and it does not
graphically connect to any other shapes. To add this spotter to the network, follow the general
directions for adding spotters to a network in the GunnShow Wiki.  The XML file for this spotter is
found in the gunns/ repository at: <i>gunns/core/GunnsSensorAnalogWrapper.xml</i>.  Do not specify
any object references for this type of spotter.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>minRange</b>: Same as [[SensorAnalog]].</li>
        <li><b>maxRange</b>: Same as [[SensorAnalog]].</li>
        <li><b>offValue</b>: Same as [[SensorAnalog]].</li>
        <li><b>nominalBias</b>: Same as [[SensorAnalog]].</li>
        <li><b>nominalScale</b>: Same as [[SensorAnalog]].</li>
        <li><b>nominalNoiseScale</b>: Same as [[SensorAnalog]].</li>
        <li><b>nominalResolution</b>: Same as [[SensorAnalog]].</li>
        <li><b>noiseFunction</b>: Same as [[SensorAnalog]].</li>
        <li><b>unitConversion</b> (default = <i>UnitConversion::NO_CONVERSION</i>): This is an
        optional units conversion the sensor can perform on its truth input before processing.  The
        valid values for this field are the <i>Type</i> enumeration in the
        <i>ms-utils/math/UnitConversion.hh</i> file.  For instance to convert the input temperature
        from Kelvin to Fahrenheit you would use: <i>UnitConversion::K_TO_F</i> here.</li>
        <li><b>nominalNoiseMult</b> (default = 0.0): This defines the nominal input-scaling noise
        amplitude in the sensed output, in fraction of total sensor output range.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>powerFlag</b>: Same as [[SensorAnalog]].</li>
        <li><b>truthInput</b>: Same as [[SensorAnalog]].</li>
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
