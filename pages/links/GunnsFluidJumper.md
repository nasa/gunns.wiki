<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidJumper</h1>
<img src="gunnshow/docs/shapes/GunnsFluidJumper.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link works in conjunction with [[GunnsFluidSocket]]s.
It extends [[GunnsFluidConductor]] with an optional <i>Jumper Plug</i>
object on either port that can connect to socket links.  See the description of the GunnsFluidSocket link
for more background info.  A jumper plug is a special object in the jumper link that interfaces with
sockets.  The plug can connect to and disconnect from a socket.  When it connects to a socket, it
attaches that port of the jumper link to the socket's control node.  When it disconnects from a
socket, it attaches that port to the socket's ambient node.  The list of available sockets to each
plug is called a <i>Socket List</i>, which is described below.</p>
<p>Like sockets, plugs can be self-sealing or not.  Self-sealing means the end of the jumper hose
is sealed when it's not connected to a socket.  Not self-sealing means the end of the hose is open,
and can flow through when it's not connected to a socket.  Plugs are optional on each end of
the jumper, so a jumper can have zero, one or two plugs
(but a jumper with zero plugs is just a regular GunnsFluidCondcutor). Plugs move the jumper ports
between nodes by using the same port mapping capability inherent to all GUNNS links.  Thus, sockets
& jumpers are really just a way to formally control and restrict where a conductor can move to.</p>
<p>We commonly use fluid sockets & jumpers to model hoses that can be moved around on a space
vehicle, along with their quick disconnects and fittings (plugs & sockets).  This gives the sim users
an intuitive and realistic way to move hoses around, rather than manipulating the link port mapping
commands directly.</p> 
<p>Like the fluid conductor, this link models gas isentropic expansion, but does not model any other
thermal effects and does not modify the mixture of the fluid passing through it.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p><b>Socket Lists</b></p>
<p>To configure a jumper, first you need to create one or more <i>socket lists</i>. A socket list is a special
object in a GUNNS network that contains a list of some of the GunnsFluidSockets that are on the drawing.
This represents the selection of available sockets to jumper plugs.  Every jumper plug
is declared as being as one of these socket list types.  A drawing can have any number of different
socket lists with different combinations of the sockets in them.  This is meant to model how certain
physical plug types are only compatible with certain sockets.  In this way, every individual jumper
plug can have its own list of sockets it can connect to, or reuse the same list as other plugs.</p>
<p>To create a new socket list, add a new Socket List object from the GUNNS_Generic.xml GunnsDraw shape library
into your network container.  It is circled in red in the picture below:</p>
<p><div align=center><img src="gunnshow/docs/shapes/GunnsFluidJumperAddSocketList.png" alt="default_img"></div></p>
<p>Now we need to configure the socket list.  Expand the socket list container by clicking the '+' button in the
side of the title bar (shown below in the first column).  Give the socket list a unique name (something
identifying what all the contained sockets have in common is most useful), by selecting the socket list
and typing the name.  The name appears in the title bar of the socket list container (2nd column below).
Then replace the data rows in the list with the names of the socket links from the drawing that are to be included.
To edit a row, double-click on it and type.  To insert a new row, select a row, then type &lt;Ctrl+Enter&gt;.  To delete
a row, select the row to be deleted and type &lt;Backspace&gt; or &lt;Delete&gt;.</p>
<p><div align=center><img src="gunnshow/docs/shapes/GunnsFluidJumperSocketListDialogue.png" alt="default_img"></div></p>
<p>Here's an example network <i>SomeNetwork</i> with some socket lists in it:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidJumperSomeSocketLists.png" alt="default_img"></div>
<p>Now that you've got your socket lists, you are ready to start adding jumpers to the drawing.
You can always edit the contents of a socket list later by expanding it and modifying the socket link names in its data rows.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>None.  Unlike most other conductors, this link can connect both ports to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b> (default = 0.0 m2, must be >= 0 and in general you should limit non-zero values
        to be between 1.0E-15 and 1.0E+15): Same as [[GunnsFluidConductor]].
        This conductivity governs flow through the link when both ends either don't have a plug and are permanently attached to a node,
        have a plug that is connected to a socket, or have a plug that isn't connected to a socket and is
        not self-sealing.</li>
        <li><b>expansionScaleFactor</b> (default = 0.0, must be (0-1)): Same as [[GunnsFluidConductor]].</li>
        <li><b>plug0</b>: Enter the name of the socket list (above) to assign to the Port 0 end of the jumper, or leave it 0 if there is no plug on this end.</li>
        <li><b>plug1</b>: Enter the name of the socket list (above) to assign to the Port 1 end of the jumper, or leave it 0 if there is no plug on this end.</li>
        <li><b>selfSealing0</b> (default = false): True means the jumper plug on Port 0 is self-sealing (see the description above).</li>
        <li><b>selfSealing1</b> (default = false): True means the jumper plug on Port 1 is self-sealing (see the description above).</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false):  Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)):  Same as [[GunnsFluidConductor]].</li>
        <li><b>malfLeakRateFlag</b> (default = false):  Initial state of the leak-thru malfunction activation flag.
        This controls the leak rate between the port nodes when the link is otherwise sealed.
        The leak applies when there is a jumper plug on either port that is not connected and is self-sealing.</li>
        <li><b>malfLeakRateValue</b> (default = 0.0 (kg/s)): The initial flow rate of the leak-thru malfunction.</li>
        <li><b>connection0</b> (default = -1):
        This is the initial socket connection of the plug on Port 0.  If there is no
        plug on Port 0 (<b>Jumper Plug 0 Type</b> = 0) then this should remain -1.
        If there is a plug, then this field must be a value from that socket list type enumeration (including NONE).
        For instance, if <b>Jumper Plug 0 Type</b> = <i>H2OFillDrainSockets</i>, then this field would be
        be <i>SomeNetwork_H2OFillDrainSockets::emu1H2OFillDrainSocket</i>, or <i>SomeNetwork_H2OFillDrainSockets::NONE</i>, etc.
        You must type out the full <i>network_socketlist::socket</i> field.  This field can cause the initial jumper
        link port connection to be different from what is shown on the drawing:
                <ul>
                <li>If there is an initial socket connection that is not NONE, and during simulation
                initialization there isn't already another jumper plug connected to that socket, then
                this plug will connect to the socket and the jumper link port will connect to that
                socket's control node.</li>
                <li>If there is a conflict because the chosen socket already has a jumper connected,
                then this plug will disconnect from that socket and the jumper link's port will connect
                to the socket's ambient node instead.</li>
                </ul></li>
        <li><b>connection1</b> (default = -1):
        This is identical to <b>connection0</b> but for the Port 1 plug.</li>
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
