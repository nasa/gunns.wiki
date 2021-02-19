<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidFlowController</h1>
<img src="gunnshow/docs/shapes/GunnsFluidFlowController.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends the GunnsFluidConductor link with the ability to control a constant mass flow
rate through the conductor.  Refer to the flow equation in
[[GunnsFluidConductor]].  This link modulates its effective
conductivity <i>G</i> to control flow rate <i>w</i> to match the desired value.  As the delta-pressure
<i>dp</i> drops, the link increases <i>G</i> to maintain the constant <i>w</i>, and
so on. This can be used to model a Flow Control Valve and similar devices.</p>
<p>The link is configured with a maximum conductance that the device can reach, corresponding to the
fully open flow area of the flow control valve.  This helps network stability and avoids dividing by
zero when the delta-pressure is very small.  The link also has a built-in proportional gain filter
on <i>G</i> that can be tuned as needed to reduce oscillation and noise in the flow when in series
with other dynamic links, like pressure regulators and so on.</p>
<p>The link has options for how it handles flow in the reverse direction. It can be configured to
either control or block reverse flow.  This is described in more detail below.</p>
<p></p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link has the same connection rules as [[GunnsFluidConductor]].
The picture below shows how it is typically used:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidFlowControllerConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsBasicConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].
        This sets the maximum conductance the link can reach when it is controlling flow rate.  For
        a flow control valve, this would correspond to the maximum throat area of the fully-opened
        valve.</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>filterProportionalGain</b> (default = 0.0, must be (0-1)): This sets the proportional
        gain of the stability filter in the link. A higher value allows the link control to the desired
        flow rate faster, but damps oscillations in the controlled rate less. A lower value causes
        more sluggish control but damps oscillations better. It is best to try a value of 1.0 and
        then lower it as needed to damp out oscillations if they occur.</li>
        <li><b>enableReverseControl</b> (default = false): This sets whether the link controls
        <i>(true)</i> or blocks <i>(false)</i> flow in the reverse direction. As with all conductors,
        flow can only go from higher to lower potential. As shown in the diagram above, forward flow
        is defined in the direction from the link's Port 0 ("inlet") to Port 1 ("exit").  Forward
        flow is always controlled as described above.  For reverse flow, the link can be configured
        to either control it in the same manner as forward flow, or to block it altogether.  Bocking
        reverse flow would be equivalent to placing a check valve in the forward direction, so this
        saves you from having to add a separate check valve link in series.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].
        This malfunction combines with the flow rate override malfunction described below, and further
        reduces the actual flow rate through the link.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfFlowRateFlag</b> (default = false): This sets the initial active <i>(true)</i> or
        inactive <i>(false)</i> state of the link's flow rate override malfunction.  When active, the
        link controls to the malfunction rate value instead of the normal rate command input.</li>
        <li><b>malfFlowRateValue</b> (default = 0.0 (kg/s)): This initializes the flow rate value for the
        malfunction.</li>
        <li><b>flowRateCommand</b> (default = 0.0 (kg/s)): This initializes the desired flow rate value for
        link to control to.  Positive or negative value can be given, but the link always uses its
        absolute value and flow can only go in the direction from higher to lower potential.</li>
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
