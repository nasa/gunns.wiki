<!DOCTYPE html>
<html>
<body>

<h1>GunnsElectSwitchUtil</h1>

<h3><u>Background</u></h3>
<p>This is a utility class that is imbedded in several types of GUNNS links.  It is not a GUNNS link
in itself.</p>
<p>Note that this class was renamed from <i>Switch</i> to <i>GunnsElectSwitchUtil</i> to follow our class naming convention, avoid confusion with the <i>switch</i> C++ keyword, and avoid name collision with any other class named <i>Switch</i> in project code.</p>
<p>The GunnsElectSwitchUtil class emulates an electrical switch, either physical or transistor.  The switch
can be configured to trip open at variable electrical current levels in either direction.  The
current trip function can also be disabled so the switch can handle infinite current. 
The switch incorporates a trip priority function to model the staggered trip
times in some electrical networks, such as in the International Space Station.  This system ensures
that the switch closest to a short circuit or trip condition is the one that opens, minimizing the
impact to the overall network as intended.</p>
<p>The GunnsElectSwitchUtil class used to have capability to trip on an input under-voltage, but this function is
no longer present.  Its configuration data attributes are still in the class but aren't used.</p>


<h3><u>How To Use in Gunnshow</u></h3>
<p>This class is not a GUNNS link, but is rather imbedded in another link class.  Because it isn't
a link it doesn't have ports or associated port connection rules.  It does have configuration and
input data, which are discussed below.</p>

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
        <li><b>defaultSwitchResistance</b> (default = 0.0668 (ohm), must be > 0 and in general you should limit non-zero values
        to be between 1.0E-15 and 1.0E+15): This is the minimum resistance the switch has when it is
        closed.  The inverse of this resistance becomes a conductance used in the parent class.</li>
        <li><b>overCurrentProtection</b> (default = true): When true, this boolean enables the over-current
        trip logic in the switch.  When false, the switch will not trip due to over-current.</li>
        <li><b>underVoltProtection</b> (default = true): This flag is not used in the model.</li>
        <li><b>minVoltage</b> (default = 105.0 (V)): This term is not used in the model.</li>
        <li><b>isTwoPortSwitch</b> (default = false): When true, this flag indicates to the parent
        link that the switch creates a flow path between the input node and an output node - in other
        words between two of the parent link's ports.  The switch must then be assigned an
        output port in the parent link via the <b>portAssigned</b> term.  When false, the parent
        link may treat the switch as an internal connection and built-in load from the input node to
        Ground.</li>
        <li><b>portAssigned</b> (default = 0, must be > 0 when <b>isTwoPortSwitch</b> = true): This
        defines which output port in the parent link the switch connects to.  It is only relevent when
        the switch is configured as a two-port switch.</li>
        <li><b>tripPriority</b> (default = 1, must be > 0): This assigns a priority level to the
        switch's trip functions.  In a network, trips between multiple objects are handled in order
        of ascending priority, i.e. objects with priority 1 can trip first, then objects with
        priority 2, etc.  This allows multiple objects in a circuit to be configured to trip in a
        realistic sequence.  Usually circuits are designed such that the object nearest a fault
        tips first, to localize the impact to the overall circuit.</li>
        <li><b>reversed</b> (default = false): This flag tells the parent link whether to reverse
        the sign of current given to the switch for evaluating the switch's trip logic.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>switchMalfFlag</b> (default = false): This flag is not used in the model.</li>
        <li><b>switchMalfValue</b> (default = 0): This term is not used in the model.</li>
        <li><b>switchIsClosed</b> (default = false): When true, this flag sets the switch's initial
        state to closed.  When false, the switch is initially open.</li>
        <li><b>posTripLimit</b> (default = 3.5 (amp), must be >= 0): This defines the positive
        current limit.  When actual current through the switch is greater than this limit, the over-current
        logic will attempt to trip the switch open.  To prevent trips in this direction from occurring,
        set this limit to a larger positive value than would ever occur, such as 1.0E15.</li>
        <li><b>negTripLimit</b> (default = -0.1 (amp), must be <= 0): This defines the negative
        current limit.  When actual current through the switch is less than this limit, the over-current
        logic will attempt to trip the switch open.  To prevent trips in this direction from occurring,
        set this limit to a larger negative value than would ever occur, such as -1.0E15.</li>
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
