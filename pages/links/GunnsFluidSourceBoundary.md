<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSourceBoundary</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSourceBoundary.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link forces a mass flow rate of fluid at a given mixture and temperature into or out of a
single node.  It is similar to [[GunnsFluidSource]], but with
these main differences:
    <ul>
    <li>It only attaches to and flows to/from a single node, whereas GunnsFluidSource flows from one
    node to another.</li>
    <li>It defines the properties of the fluid that it adds/removes from the node, whereas
    GunnsFluidSource does not.  GunnsFluidSource can only add the same fluid properties to the
    receiving node as what comes from the source node.</li>
    <li>It can be configured to flip the sign of its flow direction relative to the given flow rate
    value.</li>
    <li>It can flow Trace Compounds either by themselves, or as part of the configured fluid.</li>
    </ul>
This link is an efficient way to model an 'infinite' source or sink of fluid with the given fluid
properties.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The source boundary link has only one port, Port 0. It can
be attached to any kind of node, as shown below.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidSourceBoundaryConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>N/A.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>flipFlowSign</b> (default = false): This determines which direction (to or from the
        attached node) the link flows relative to the <b>flowDemand</b> value.  When this term is
        false (the default), a positive value of flowDemand causes flow into the attached node, and
        a negative flowDemand causes flow out of the node.  When this term is true, a positive value
        of flowDemand causes flow out of the node and a negative value flows into the node.</li>
        <li><b>traceCompoundsOnly</b> (default = false): This determines whether the link only flows
        Trace Compounds or not.  A value of true will only flow the trace compounds defined in
        <b>internalFluid</b> and won't flow the regular fluid consituents.  If this value is true,
        then the link requires there to be a Trace Config object in the network.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction
        activation flag.  This malfunction reduces the actual flow rate to/from the link from the
        <b>flowDemand</b> value.</li>
        <li><b>malfBlockageValue</b> (default = 0.0, must be (0-1)): Initial state of the blockage
        malfunction activation value. A value of 0.0 is the same as no blockage at all, and 1.0
        completely blocks all flow.</li>
        <li><b>flowDemand</b> (default = 0.0 (kg/s), and non-zero magnitudes should be kept between
        E-15 and E+15):  This is the initial source mass flow rate. The direction of the flow to or
        from the node depends on the sign of this term and the <b>flipFlowSign</b> flag above.</li>
        <li><b>internalFluid</b> (default = 0, must not = 0): Pointer to a Fluid State drawing
        object (which is a PolyFluidInputData), which defines the properties of the fluid that is
        added to or removed from the node: specifically the fluid's mixture and temperature. For
        example, to use a Fluid State named <i>fluidDefault</i>, the syntax in this field would be:
        <i>&fluidDefault</i>.
            <ul>
            <li>The Fluid State's <b>traceCompounds</b> object determines how the Trace Compounds
            are handled, and this differs depending on the <b>traceCompoundsOnly</b> flag as follows:
                <ul>
                <li>If false, then this object defines the mole fraction of each TC present in the
                bulk fluid flow rate set by <b>flowDemand</b>, and these should all be >= 0.</li>
                <li>If true, then this object defines the mass flow rate of each TC relative to the
                value of <b>flowDemand</b>, in (kg/s).  These can have any positive or negative
                value, so that some TC's can flow into the node and some out at the same time.  For
                instance, if <b>flowDemand</b> = 1.0 (kg/s) and the <b>traceCompounds</b> values are
                0.1 and -0.5, then the TC's would flow into the node at 0.1 (kg/s) and out at
                0.5 (kg/s), respectively.</li>
                </ul></li>
            </ul></li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Pressure Stability:</b> this link is susceptible to the same stability problems in a
        network as the fluid source link.  See the description of this problem in
        [[GunnsFluidSource]].</li>
        <li><b>Pulling Negative Masses:</b> when used to flow fluid out of a node, care must be taken
        by the user to not set <b>fluidDemand</b> such that it can pull more mass out of the node than
        is present in the node or can be resupplied by the network.  This applies to both the total
        mass and any individual fluid constituent's masses.  This is the same general issue as the
        <b>Pressure Stability</b> disussed above, but in this case the specific results are:
            <ul>
            <li>Negative pressure in the node (which is bad), and</li>
            <li>Non-conservation of mass (which is bad).</li>
            </ul></li>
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
