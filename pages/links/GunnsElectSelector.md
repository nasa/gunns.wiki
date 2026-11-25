<!DOCTYPE html>
<html>
<body>

<h1>GunnsElectSelector</h1>
<img src="gunnshow/docs/shapes/GunnsElectSelector.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link creates a conductance from the input port 0 to the output port selected by the user.
The user can change the output port selection in runtime.  The link is dynamically configured with
one or more output ports in the drawing.  The output port numbers range from 1 to the total number
of ports - 1.  In runtime, a port selection <= 0 or >= the number of ports turns off the connection,
isolating all ports.  The connection is similar in function to the
[[GunnsBasicConductor]] link.  Current can flow in either direction.</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>This is a variable-port link, and can have any number 2 or more ports.</p>

<p>The picture below shows a typical setup.  The 'input' node is on Port 0, and 1 or more 'output'
nodes are on Ports 1 and up.  Note the GunnsDraw shape doesn't care where you connect ports, so flip
or rotate the shape as needed for clarity in your drawing.</p>

<div align=center><img src="gunnshow/docs/shapes/GunnsElectSelectorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>This link must connect to at least 2 nodes.  Port 0 is always the
        input port, and port 1 is always the first output port.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>defaultConductance</b> (defaults to 0.0): Same as <b>defaultConductivity</b> in
        [[GunnsBasicConductor]].</li>
        <li><b>mPortLabels</b> (defaults to 0, must be a curly-braced set of comma-separated
        strings, i.e. <i>{"Input", "Output1", "Output2"}</i>: This defines a label for each port for
        reference on user displays.  GunnsDraw uses your entry as the right-hand side of a C++ array
        initializer, i.e. <i>std::string array[] = {"Input", "Output1", "Output2"}</i>
        so your entry must be syntactically correct.  The number of values in the set must match the
        number of ports you have defined by connected ports.  If labels are not desired,
        then enter "" for each port, i.e. <i>{"", "", ""}</i></li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (defaults to false): This blocks the effective conductance of
        the connection, just like the blockage malfunction in a 
        [[GunnsBasicConductor]].</li>
        <li><b>malfBlockageValue</b> Same as [[GunnsBasicConductor]].</li>
        <li><b>selector</b> (defaults to 0): This is the initial selected port number of the
        connection.  Selecting between 1 and the number of ports minus 1 will initially connect that
        output port to the input port 0.  Any other value will disconnect the input port 0 from any
        of the outputs.</li>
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
