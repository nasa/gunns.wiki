<!DOCTYPE html>
<html>
<body>

<h1>GunnsSolarArrayRegulator</h1>
<img src="gunnshow/docs/shapes/GunnsSolarArrayRegulator.png" alt="default_img">

<h3><u>Background</u></h3>
<p><b><font color="red">NOTE: this link is obsolete and replaced by
[[GunnsElectPvRegConv]].</font></b></p>
<p>This link is a specialized [[ConverterElect]] that regulates the
output voltage of a [[SolarArray]] to vehicle loads.  It can also
control the output current through one of the loads -- this is typically used to trickle-charge a
battery from the solar array at a specified current.  The battery is typically a
[[GunnsElectBattery]] link, but it can in fact be any
[[GunnsBasicConductor]] or derived link type.</p>
<p>In typical operation, when there is enough sunlight incident on the solar panels, the solar array
regulator will power the vehicle and charge the battery from the solar array.  When there isn't
enough sunlight, the input voltage from the solar array will drop until it can't sustain the vehicle
loads, at which point the regulator will switch off the array and let the battery begin discharging
and supplying the vehicle loads. When the sun comes back up, the regulator takes over the vehicle
and begins charging the battery again, and so on.</p>
<p></p>


<h3><u>How To Use in Gunnshow</u></h3>
<p>This picture shows how to connect the GunnsSolarArrayRegulator link to nodes:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsSolarArrayRegulatorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 1 and 3 (the bottom-most ports on the shape graphic's input & output sides,
        respectively, can only be connected to the Ground node, like shown above.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>battery</b> (default = 0, must not = 0): This is the address of the conductive load
        (such as a battery) to control the output current to.  The syntax is <i>&network->(link name)</i>,
        such as <i>&network->battery</i>.</li>
        <li><b>outVoltageSensorConfig</b>: same as [[ConverterElect]].</li>
        <li><b>outCurrentSensorConfig</b>: same as [[ConverterElect]].</li>
        <li><b>outputConductance</b>: same as [[ConverterElect]].</li>
        <li><b>converterOffConductance</b>: same as [[ConverterElect]].</li>
        <li><b>tripPriority</b>: same as [[ConverterElect]].</li>
        <li><b>standbyPower</b>: same as [[ConverterElect]].</li>
        <li><b>trickleChargeRate</b> (default = 0 (amp), must be > 0): This is the desired rate at
        which the battery is charged when there is sufficient power available from the solar array.</li>
        <li><b>regulatedVoltageLowLimit</b> (default = 0 (v), must be > 0): This defines the lower
        voltage limit that the regulator can control to.</li>
        <li><b>regulatedVoltageHighLimit</b> (default = 0 (v), must be > <b>regulatedVoltageLowLimit</b>):
        This defines the upper voltage limit that the regulator can control to.  While the regulator
        is feeding the vehicle loads and charging the battery, the regulated voltage can drift within
        these limits as needed.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: same as [[ConverterElect]].</li>
        <li><b>malfBlockageValue</b>: same as [[ConverterElect]].</li>
        <li><b>outVoltageSensorInput</b>: same as [[ConverterElect]].</li>
        <li><b>outCurrentSensorInput</b>: same as [[ConverterElect]].</li>
        <li><b>malfOpOverCurrentFlag</b>: same as [[ConverterElect]].</li>
        <li><b>malfOpOverVoltageFlag</b>: same as [[ConverterElect]].</li>
        <li><b>malfRegulatedVoltageFlag</b>: same as [[ConverterElect]].</li>
        <li><b>inputVoltage</b>: same as [[ConverterElect]].</li>
        <li><b>regulatedVoltage</b>: same as [[ConverterElect]].</li>
        <li><b>efficiency</b>: same as [[ConverterElect]].</li>
        <li><b>outputOverCurrentLimit</b>: same as [[ConverterElect]].</li>
        <li><b>outputOverVoltageLimit</b>: same as [[ConverterElect]].</li>
        <li><b>outputOverCurrentTripActive</b>: same as [[ConverterElect]].</li>
        <li><b>outputOverVoltageTripActive</b>: same as [[ConverterElect]].</li>
        <li><b>inputOverVoltageLimit</b>: same as [[ConverterElect]].</li>
        <li><b>inputUnderVoltageLimit</b>: same as [[ConverterElect]].</li>
        <li><b>inputOverVoltageTripActive</b>: same as [[ConverterElect]].</li>
        <li><b>inputUnderVoltageTripActive</b>: same as [[ConverterElect]].</li>
        <li><b>proportionalGain</b> (default = 0, must be > 0): This is the proportional gain on the
        P-D filter that the regulator uses to control the battery charge current.  Higher values result
        in faster control to the desired charge current, but too high can cause oscillation in
        the output.  Lower vales are more stable, but cause a slower approach to the desired charge
        current.</li>
        <li><b>derivativeGain</b> (default = 0, must be > 0): This is the derivative gain on the
        P-D filter that the regulator uses to control the battery charge current.  In general,
        values between around 10% - 25% of the <b>proportionalGain</b> usually work best.</li>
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
