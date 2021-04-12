<!DOCTYPE html>
<html>
<body>

<h1>GUNNS Electrical User Load Spotters</h1>

<h3><u>Background</u></h3>
<p>These are GUNNS Spotter classes that provide a flexible interface between vehicle equipment models
and the electrical circuit that powers them.  These can be used as the electrical aspect of equipment
such as valve controllers, pump motors, heaters, etc.</p>
<p>There are currently two variants User Load Spotters that you can use:
        <ul>
        <li><b>GunnsElectResistiveUserLoad</b>: models a resistive load.</li>
        <li><b>GunnsElectConstantPowerUserLoad</b>: models a constant-power load.</li>
        </ul>
</p>


<h3><u>How To Use in Gunnshow</u></h3>
<p>Because these classes are GUNNS spotters, not links, they don't have ports or associated port
connection rules.  They do have configuration and input data, which are discussed below.</p>
<p>You don't have to put these spotters in a GunnShow drawing, but you can.  If you do, you must use
its "Add an object reference to the spotter" control in the New Spotter window to give it the
addresses of its configuration & input data objects contained elsewhere in the network.  These should
be exactly: <i>&netConfig.Instance</i> and <i>&netInput.Instance</i>, in that order, where <i>Instance</i>
is the name of the spotter instance on the drawing.  Below is an example of an instance called
<i>resistiveLoad</i> and what its shape data would look like after you completed adding it to the
drawing:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsElectUserLoadShapeData.png" alt="default_img"></div>

<h3><u>How To Use Outside of Gunnshow</u></h3>
<p>You can also define these spotters in any other class, not just GunnShow networks.  This can be
useful to group the user loads for a particular subsystem model into its own "electrical aspect"
class.  Since it only contains user loads, and not an actual circuit, this electrical aspect class
doesn't need to be a GUNNS network.</p>
<p>The spotter is initialized and cycled in run-time by the object that points to it, such as a
GunnsElectUserLoadSwitch link.  However, you also have the option of not pointing to it at all; in
this case the spotter isn't cycled in run-time, and its outputs to its interfaced subsystem models
are constant.  This "magic power" mode is useful for when you have a model that needs an ideal
power flag from the spotter, without actually connecting the spotter to an electrical network.  Some
of the spotter's input data, detailed below, sets up these output terms to their desired magic power
values.  However for this to work, the spotter still must be initialized by something.  Since in this
case there's no GunnsElectUserLoadSwitch link to initialize it, another option is for the spotter's
container class to do it.  Therefore, when creating these custom electrical aspect
container classes, it's always a good idea to call the spotter's <i>initLoad</i> method to provide
for the magic power option.</p>
<p>Below is an example of how this kind of electrical aspect container class would be coded:</p>

<div align=center><img src="gunnshow/docs/shapes/GunnsElectUserLoadNonGunnShow.png" alt="default_img"></div>


<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>underVoltageLimit</b> (default = 0.0 (ohm), must be >= 0): This is the minimum voltage
        for which the user load will output a True power valid flag to the interfaced subsystem model.</li>
        <li><b>resistanceNormal</b> or <b>powerNormal</b> (default = 0.0 (ohm or W), must be >= 0):
        This is the default resistance or power load of the resistive or constant-power user load,
        respectively, when it is in the LoadON mode.</li>
        <li><b>resistanceStandby</b> or <b>powerStandby</b> (default = 0.0 (ohm or W), must be >= 0):
        This is the default resistance or power load of the resistive or constant-power user load,
        respectively, when it is in the LoadSTANDBY mode.</li>
        <li><b>fuseCurrentLimit</b> (default = 0.0 (amp)): this is the electrical current limit above which
        the fuse trips.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>initialMode</b> (default = 0): This is the initial mode the user load is in. Here you
        can use either integer values 0, 1, 2, or the enumerated equivalents: LoadOFF, LoadON,
        LoadSTANDBY respectively.</li>
        <li><b>initialVoltage</b> (default = 0 (v), must >= 0): This is the initial voltage input to
        the user load from its power supply.  In the "magic power" case, this value persists as a
        constant voltage output to interfaced models.</li>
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
