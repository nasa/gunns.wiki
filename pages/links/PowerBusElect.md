<!DOCTYPE html>
<html>
<body>

<h1>PowerBusElect</h1>

<p><b>NOTE: this link is deprecated</b>, and the link warns about this when it initializes.  It is
obsoleted by placing instances of [[SwitchElect]] or [[GunnsElectUserLoadSwitch]] links in parallel,
sharing the same input node, which is more flexible and is fully supported by GunnsDraw.  See
[[GunnsElectUserLoadSwitch]] for an example.  This page is kept for users of existing models.</p>

<h3><u>Background</u></h3>
<p>The Power Bus is a non-intelligent, single-port link that distributes power from its input node to
a configurable number of user loads (1 or more).  The loads are objects of the <i>UserLoadBase</i>
type from <i>gunns/aspects/electrical/UserLoad/</i>, i.e. <i>ResistiveLoad</i> or
<i>ConstantPowerLoad</i> objects (see [[GunnsElectUserLoad]] for more on user loads).  The loads
reside outside the link, and the link holds pointers to them.</p>

<p>The power bus has no trip logic of its own, so all trips are handled either upstream of the power
bus or in the user loads themselves.  It has no ports for the loads' return path: all the load current
leaves the input node to Ground, as if every load discharged to the circuit return line.</p>

<p>Every pass, the link:</p>
        <ul>
        <li>Gives each load the input node voltage, and steps the load so it can update its resistance
        or power for its current operating mode (on, off or standby).</li>
        <li>Sums the conductance (1 / resistance) of all the resistive loads.  Resistances outside
        (0 - 1E8 ohm) are ignored.</li>
        <li>Sums the power of all the constant-power loads, and converts it to an equivalent conductance:
        <i>G</i> = <i>P</i> / <i>V</i><sup>2</sup>.</li>
        <li>Limits each of these two total conductances to no more than <b>maxConductance</b>, and
        zeroes them if they're below 1E-8 (1/ohm).</li>
        <li>Adds both conductances to the input node's diagonal in the network admittance matrix, along
        with a tiny conductance to ground that keeps the input node from floating when it is disconnected
        from the rest of the network.</li>
        </ul>

<p>If any of the loads is a constant-power load, the link is non-linear, since its conductance
depends on the voltage solution.  The network must then be solved with the non-linear solver.</p>

<p>The output current from the input node is <i>I</i> = <i>G<sub>total</sub></i> * <i>V</i>, and the
power consumed is <i>P</i> = <i>I</i> * <i>V</i>.</p>

<p>The link can optionally have a [[GunnsBasicJumperPlug|GunnsBasicJumper]] on its input port, so the
whole bus can be plugged into different [[GunnsBasicSocket]]s during run-time.  When the plug is
disconnected and is self-sealing, the bus is sealed: it carries no current to any of its loads.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The <i>Power Bus</i> shape is in the <i>gunns/draw/libraries/GUNNS_Electric.xml</i> shape library.
Its single port (Port 0) connects to the input node, such as the output node of a switch or the
power bus node of the vehicle EPS.</p>

<p>However, the network code that GunnsDraw exports for this link won't compile as-is.  This link's
<i>initialize()</i> method takes an array of pointers to the user load objects and a port array, but
the exported code calls it like a regular variable-port link.  You must edit the generated network
code to create the user load objects and pass them in.  This is one reason to use parallel
[[GunnsElectUserLoadSwitch]] links instead.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>The link has one port (Port 0), the input.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Don't connect Port 0 to Ground, because then the loads get no voltage.</li>
        <li>Use the non-linear network solver if any of the loads are constant-power loads.</li>
        </ul>

<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>numLoads</b> (default = 0, must be > 0): The number of user loads on the bus.  This must
        match the number of user load objects passed to the link's <i>initialize()</i> method.</li>
        <li><b>plug0</b> (default = 0): Optional pointer to a jumper plug object for the input port.
        Leave this 0 if the bus doesn't use a plug.</li>
        <li><b>selfSealing0</b> (default = true in the class, false in the GunnsDraw shape): When true,
        the bus carries no current when its plug is disconnected from all sockets.  This only applies
        when <b>plug0</b> is used.</li>
        </ul>

<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>, <b>malfBlockageValue</b>: These are inherited from GunnsBasicLink,
        but this link doesn't use them.  Use the user loads' own operating modes and malfunctions
        instead.</li>
        <li><b>maxConductance</b> (default = 1.3E5 (1/ohm) in the class, 0.0 in the GunnsDraw shape,
        must be > 0): The upper limit on each of the total resistive-load and total constant-power-load
        conductances.  Note you must change this from the GunnsDraw shape's default of 0.0.</li>
        <li><b>minConductance</b> (default = 1.0E-8 (1/ohm)): Intended to be the conductance below which
        the loads are treated as open circuits.  However, the link doesn't actually use this input value,
        and always uses 1E-8 (1/ohm) instead.</li>
        <li><b>connection0</b> (default = -1): The index of the socket the plug is initially connected
        to, from the plug's socket list.  -1 means not connected.  This only applies when <b>plug0</b> is
        used.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>The exported network code doesn't compile:</b> See <i>How To Use in GunnsDraw</i> above.</li>
        <li><b>Initialization error "Max Conductance must be greater than 0":</b> The GunnsDraw shape
        defaults <b>maxConductance</b> to 0.0.  Set it to a positive value, such as the class default of
        1.3E5.</li>
        <li><b>Initialization error "Number of Loads must be greater than or equal to 1":</b> Set
        <b>numLoads</b> to the number of user loads, which must be at least 1.</li>
        <li><b>Deprecation warning at initialization:</b> This is expected.  Consider replacing the bus
        with parallel [[GunnsElectUserLoadSwitch]] links.</li>
        </ul>
</p>


<h3><u>References</u></h3>
<p>
        <ul>
        <li><i>gunns/aspects/electrical/PowerBus/PowerBusElect.hh</i></li>
        <li><i>gunns/aspects/electrical/UserLoad/UserLoadBase.hh</i></li>
        </ul>
</p>


</body>
</html>
