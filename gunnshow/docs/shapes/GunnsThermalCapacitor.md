<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalCapacitor</h1>
<img src="gunnshow/docs/shapes/GunnsThermalCapacitor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsBasicCapacitor]] and represents a
lump of mass and its ability to store heat as <i>thermal capacitance</i>.
This link applies its capacitance at the attached basic node.  Nodes with an attached capacitor or
similar link are called capacitive nodes, those that do not are called non-capacitive nodes.</p>
<p>All nodes in a thermal network should usually have capacitance, because in a physical system there is
always some thermal mass associated with the point at which we want to model and observe a temperature.</p>
<p>The capacitor link has user controls to edit the capacitance and to override the node temperature.</p>
<p>Thermal capacitance has units of (J/K) and represents the amount of heat (Joules) to flow
into the node to raise its temperature by 1 Kelvin.  A useful relationship exists between the capacitance
<i>C</i>, and the mass <i>m</i> and Specific Heat <i>Cp</i> of the material represented by the node:</p>
<p><div align=center>C = m * Cp</div></p>
<p>The temperature of the mass represented by the capacitor is assumed to be uniform
thoughout the entire lump of mass and is equal to the attached node's potential.  So, wherever you want a
unique temperature to be modeled in a system, place a node at that point with a thermal capacitor
attached.  Calculate the capacitance from the represented mass of material and the material's specific
heat from the above relationship.  Specifc heat is an intrinsic property of materials that is usually
well-documented.  A capacitor can represent a mix of different materials - simply sum their individual
m * Cp products.</p>
 

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This picture shows the proper way the thermal capacitor is connected to a node (we re-use the fluid
capacitor's picture because it is attached in the exact same way):</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidCapacitorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to a non-Ground node.</li>
        <li>Port 1 must connect to the Ground node. This port is optional. If not drawn, GunnsDraw will automatically connect it to the Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Never put more than one capacitor or other capacitive link on the same node.</li>
        <li>Capacitance provides stability to thermal networks.  Fortunately, thermal systems tend
        to change slowly, so this stability is less of an issue than in fluid and electrical networks.
        However it is still a good idea to account for all of the real thermal mass of the modeled
        system at the appropriate node locations in the network.</li>
        <li>A "feature" of GUNNS is that any node or nodes that are isolated from any capacitance or
        temperature/flow sources have their temperature solve to zero.  This is because non-capacitive
        nodes represent zero thermal mass and temperature is therefore undefined -- the GUNNS
        solver handles this ambiguity by setting it to zero.  To avoid a sensor detecting zero temperature
        in an isolated node, add some small non-zero capacitance to the node.  This is another reason
        to put capacitors on all nodes in thermal networks.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>editCapacitanceGroup</b> (default = -1): this is currently not used in GunnShow thermal
        networks.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction activation flag.
        <font color="red">NOTE:</font> the blockage malfunction is deliberately not implemented in this link and has no
        effect.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage malfunction activation value.</li>
        <li><b>capacitance</b> (default = 0.0 W/K, must be >= 0): Initial capacitance of the thermal
        mass.  This is usually constant for most objects but is technically "input data" to allow
        for changing capacitance (if an object sheds or gains some mass, etc).</li>
        <li><b>potential</b> (default = 294.261 K, must > 0): This is the intial temperature of the
        thermal mass.  It overrides the initial temperature of the attached node.</li>
        <li><b>malfTemperatureOverrideFlag</b> (default = false): Initial state of the temperature
        override malfunction.  This malfunction forces the attached node temperature to the given
        malfunction value as long as this flag is true.</li>
        <li><b>malfTemperatureOverrideValue</b> (default = 294.261 K): Initial temperature value of
        the temperature override malfunction.</li>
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
