<!DOCTYPE html>
<html>
<body>

<h1>GunnsElectPvRegShunt</h1>
<img src="gunnshow/docs/shapes/GunnsElectPvRegShunt.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models an output voltage regulator for a
[[GunnsElectPvArray]] that uses shunting of
array strings to control the output voltage, similar to the Sequential Shunting Units
(SSU) in the ISS.</p>
<p>This link, paired with a [[GunnsElectPvArray]], is intended to
be an improvement over the old ISS <i>SSU</i> and <i>SolarArray</i> link pairing.</p>
<p>In this shunting control scheme, some of the array strings are tied to the regulator
output channel until the demanded power load from downstream is met and the desired
voltage setpoint begins to be exceeded -- then the remaining strings are shunted
(short-circuited) to reduce their voltage and wasted power to safe levels.</p>
<p>This link allows the order in which the strings are loaded & shunted to be customized,
or the order can be defaulted to the same order they're defined in the attached array.</p>
<p>This link has an execution order dependency on the GunnsElectPvArray it interfaces
with.  This link must be initialized and stepped after the array.  This order can be
established with proper setup in the GUNNS network, described below.</p>
<p>This link currently has 2 operating states, which it automatically switches between:</p>
        <ul>
        <li>REG: when the array can meet the demanded power load from the downstream circuit,
        the output voltage is regulated and the above string loading & shunting scheme
        is used.  This link acts like a potential source on the output node, loads the
        array strings individually, a total load is placed on the input node that
        approximates the average array load, and the two nodes are not directly
        connected.</li>
        <li>OFF: when the link is disabled by command input, or when the array can't meet the
        demanded power load at the regulator voltage, or can't meed a minimum power output
        value.  All strings are shunted and the output node is isolated and unregulated.</li>
        </ul>
<p>This link models the waste heat produced by its internal resistance and the shunted strings
power.</p>
<p>This link can use optional [[GunnsSensorAnalogWrapper]]
spotters for input and output voltage and current. Optional trip functions can also be used with or
without these sensors.</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This is a two-port GUNNS link.  The recommended use is pictured below:</p>
<ul>
<li>Port 0 is the input node, shared with the array output.</li>
<li>Port 1 is the output node to the downstream circuit, whose voltage is controlled.</li>
</ul>
<div align=center><img src="gunnshow/docs/shapes/GunnsElectPvRegShuntConnections.png" alt="default_img"></div>

<p><b>Order Dependency:</b></p>
<p>This link must run after the array in the network.  This can be set up in the drawing in
one of two ways:</p>
        <ul>
        <li>Select the regulator link. Then in the Arrange tab of the Draw.io Format Panel (right-hand side),
        click the To Front button.</li>
        <li>Simply adding the regulator onto the drawing after the array has been added.  Cutting
        and re-pasting the regulator will do the same.</li>
        </ul>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot be connected to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>The Port 0 input node should only be connected to this link, and one PV array.  Make no
        other connections to it.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>outputConductance</b> (default = 0 (1/ohm), must be > 0): This is the conductance of
        the regulator output channel, also the inverse of the regulator's internal resistance.
        Lower values create more of a droop in the output voltage under increasing loads.  The
        electrical current through this resistance contributes to the regulator's waste heat output.</li>
        <li><b>shuntConductance</b> (default = 0 (1/ohm), must be > 0): This is the conductance of
        the load placed on each array string when it is shunted.  The electrical current through
        this resistance contributes to the regulator's waste heat output.  Strings are usually
        shunted through a high conductance (short-circuited) to keep this waste heat low.</li>
        <li><b>array</b> (default = 0, must not be 0): This is the address of the [[GunnsElectPvArray]]
        link to be regulated.  For an array named "PvArray", this syntax would be <i>&network->PvArray</i>.</li>
        <li><b>inCurrentSensor</b> (default = 0): This is the address of the optional
        [[GunnsSensorAnalogWrapper]] to be used for the
        regulator's input current sensor.  If no sensor is desired, leave this as 0.  Otherwise
        provide the address of the spotter in the network.  For example if the spotter is called
        "SarInAmpsSensor", then you'd use <i>&network->SarInAmpsSensor</i> here.</li>
        <li><b>inVoltageSensor</b> (default = 0): similar to <b>inCurrentSensor</b> but for the input
        voltage sensor.</li>
        <li><b>outCurrentSensor</b> (default = 0): similar to <b>inCurrentSensor</b> but for the output
        current sensor.</li>
        <li><b>outVoltageSensor</b> (default = 0): similar to <b>inCurrentSensor</b> but for the output
        voltage sensor.</li>
        <li><b>inputOverCurrentTrip</b> (default = 0 (amp)): This is the value above which the input
        current will cause the regulator to trip off.  To enable this trip function, specify a non-
        zero value here.  To disable this trip function, leave it zero.</li>
        <li><b>inputOverVoltageTrip</b> (default = 0 (v)): Similar to <b>inputOverCurrentTrip</b> but
        for the input voltage.</li>
        <li><b>outputOverCurrentTrip</b> (default = 0 (amp)): Similar to <b>inputOverCurrentTrip</b> but
        for the output current.</li>
        <li><b>outputOverVoltageTrip</b> (default = 0 (v)): Similar to <b>inputOverCurrentTrip</b> but
        for the output voltage.</li>
        <li><b>outputUnderVoltageTrip</b> (default = 0 (amp)): This is the value below which the output
        voltage will cause the regulator to trip off.  To enable this trip function, specify a non-
        zero value here.  To disable this trip function, leave it zero.</li>
        <li><b>tripPriority</b> (default = 0, must >= 0): This specifies the priority for this link's
        trips relative to other link trip functions in the network.  A value of zero will disable
        all trips.  Above zero, lower values will trip first relative to other links.  In general,
        an electrical system will be designed such that trips occur downstream first.  Because this
        is a power source, this will probably trip after downstream links, so this would have a higher
        value than the downstream link's value.</li>
        <li><b>mStringLoadOrder</b> (Trick Input File only): This is an optional list of array
        sections and strings that customizes the order in which the regulator loads and shunts the
        strings.  By default, the regulator will load them in increasing order of section & string
        number.  This list allows you to load them in any other order.  When using this list, note the
        following rules:
            <ul>
            <li>Create the list from the Trick Input File by calling the link config data's <i>addStringLoadOrder(section, string)</i>
            method, once for each string in the array.  The section and string numbers count from
            zero, and the string count is relative to the number of strings in the section.</li>
            <li>For example, to load an array having 3 sections of 2 strings each in reverse order
            you'd have in the input file:
                <ul><i>
                <li>simObject.network.netConfig.regulator.addStringLoadOrder(2, 1)</li>
                <li>simObject.network.netConfig.regulator.addStringLoadOrder(2, 0)</li>
                <li>simObject.network.netConfig.regulator.addStringLoadOrder(1, 1)</li>
                <li>simObject.network.netConfig.regulator.addStringLoadOrder(1, 0)</li>
                <li>simObject.network.netConfig.regulator.addStringLoadOrder(0, 1)</li>
                <li>simObject.network.netConfig.regulator.addStringLoadOrder(0, 0)</li>
                </ul></i></li>
            </li>
            <li>You must have exactly one entry for every string in the array.</li>
            <li>Note that the array allows a different number of strings in each section, so this list
            must match the actual number of strings in each section.</li>
            <li>Duplicate entries will cause an error.</li>
            <li>Entries with bad section or string numbers will cause an error.</li>
            <li>This list is not set in GunnsDraw and you won't see it in the link shape data.</li>
            <li>To use the default loading order, simply ignore this list by making no entries to it.</li>
            </ul>   
        </li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>voltageSetpoint</b> (default = 0.0 (v), must be > 0): Initial value of the regulated
        output voltage setpoint that the regulator tries to control to.</li>
        <li><b>powered</b> (default = false): Initial powered flag for the regulator.  <i>false</i>
        unpowers the regulator, and <i>true</i> powers it.</li>
        <li><b>enabled</b> (default = false): Initial enable flag for the regulator.  <i>false</i>
        disables the regulator, and <i>true</i> enables it.</li>
        <li><b>minOperatePower</b> (default = 0.0 (W)): This is the minimum available power from the
        solar array at the <b>voltageSetpoint</b> voltage required for this regulator to operate.  If
        the array can't make this minimum power, this regulator remains in the OFF state, and won't
        return to the REG state until the array can exceed this power.  This is useful to keep the
        regulator from oscillating between REG and OFF states when the array is under low light
        conditions or is degraded.  We recommend setting this to greater than zero and less than the
        array's maximum regulated output in full lighting conditions.  The array's maximum regulated
        output at any time can be seen in this link's <i>mPvBulkPowerAvail</i> term. </li>
        </ul>

<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Runtime initialization error "array link not initialized before this link."</b>:
        This error message appears in the H&S log if you've not set the proper order dependency
        between the array and this regulator.  See the <b>Order Dependency</b> section above.</li>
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
