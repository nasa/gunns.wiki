<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalPhaseChangeBattery</h1>
<img src="gunnshow/docs/shapes/GunnsThermalPhaseChangeBattery.png" alt="default_img">

<h3><u>Background</u></h3>


<p>This models a
<a href = "https://en.wikipedia.org/wiki/Thermal_Battery#Phase_Change_Thermal_Battery">Phase Change Thermal Battery</a>
for heat storage.  The battery casing contains a mass
of material with a significant thermal capacity.  This link can model the thermal capacity (as
its mass times the specific heat) for two different phases of matter of the material (typically
ice & liquid), and the heat of phase change between the phases.  The specific heats and heat of
phase change are provided as configuration data, so the link can model any kind of material and
any two phases.  The link labels these phases as "hot" and "cold" since they can be applied to
any arbitrary paring of phases.  Liquid (hot) and Ice (cold) are the most typical, but you can
use any phases.</p>
<p>When all of the phase-change material is in the same phase, either below (cold phase) or above
(hot phase) the phase change temperature, this link acts like a regular
[[GunnsThermalCapacitor]],
applies a capacitance to the Port 0 node, and heat into or out of the node changes its
temperature.  However while in mixed-phase, the link switches to a [[GunnsBasicPotential]] to constrain
the node to the phase change temperature, and any heat into or out of the node goes into phase
change.</p>
<p>This is a 1-port link.  We do away with the Port 1 in other capacitor-type links since it's never
used in the thermal aspect.</p>
<p>There is a leak malfunction for leaking out the hotter phase when it is present.  The hotter
phase is usually the less viscous and more prone to escape the battery through cracks in the
enclosure, etc.</p>
<p>This link can update the node temperature when the network is in DUMMY mode, just like the
[[GunnsThermalCapacitor]].  It can also keep updating the
battery temperature when connected to the network Ground node.</p>
<p>Assumptions & Limitations:</p>
        <ul>
        <li>Internal fluid properties like pressure & thermal expansion are not modeled.</li>
        <li>The phase change temperature is constant.</li>
        <li>The specific heats are constant.</li>
        <li>The entire battery & phase-change medium always has uniform temperature.</li>
        </ul>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>Below is an example aspect diagram of the typical model uses.</p>
        <ul>
        <li>The node connnected to Port 0 represents the battery thermal mass.</li>
        <li>These kinds of batteries are most typically used to exchange heat with fluid loops
        passing through them.  That is shown as the sim-bus interface with the fluid heat exchanger
        shape in the diagram below.</li>
        <li>The link can also exhange heat with other objects elsewhere in the thermal network.
        This happens automatically and doesn't require a sim-bus interface.</li>
        </ul>
<div align=center><img src="gunnshow/docs/shapes/GunnsThermalPhaseChangeBatteryConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>This link can attach to any node in a thermal network.  If connected to
        the network Ground node, the link won't affect the Ground node, but it will still update the
        internal battery state in response to external fluxes from the sim-bus.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>N/A</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>phaseChangeTemperature</b> (default = 0 K, must > 0): This is the temperature at
        which the phase change occurs.  For instance, a liquid/ice water battery would use the
        freeze/melting point of water at 273.15 K.</li>
        <li><b>phaseChangeHeat</b> (default = 0 (J/g), must > 0): This is the heat or enthalpy of
        phase change of the working material.  For a liquid/ice water battery, this would be the
        <a href = "https://en.wikipedia.org/wiki/Enthalpy_of_fusion">heat of fusion</a> of
        water at 333.55 J/g.</li>
        <li><b>hotPhaseSpecificHeat</b> (default = 0 J/g/K, must > 0): This is the
        <a href = "https://en.wikipedia.org/wiki/Heat_capacity#Intensive_properties">specific heat</a>
        of the working material in its hot phase. For a liquid/ice water battery, this would be the
        value for liquid water at 4.22 J/g/K.</li>
        <li><b>coldPhaseSpecificHeat</b> (default = 0 J/g/K, must > 0): This is the specific heat
        of the working material in its cold phase. For a liquid/ice water battery, this would be the
        value for water ice at 2.05 J/g/K.</li>
        <li><b>structureCapacitance</b> (default = 0 J/K, must > 0): This is the heat capacity of the
        rest of the battery structure (such as the shell) that isn't the phase-change material.
        This is similar to the <b>capacitance</b> term in the
        [[GunnsThermalCapacitor]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>mass</b> (default = 0 kg, must > 0): This is the initial mass of the phase-change
        material. We consider this "input data" since it can change in run-time from the hot-phase
        leak malfunction.</li>
        <li><b>temperature</b> (default = 0 K, must > 0): This is the initial temperature of the
        battery and its phase-change mass.</li>
        <li><b>hotPhaseFraction</b> (default = 0 K, must be (0-1)): This is the initial fraction of
        the phase-change <b>mass</b> that is in the hotter phase.  You only need to specify this
        value if you want to initialize the battery in mixed-phase.  If you set this to > 0 and < 1,
        then the battery will ignore your initial <b>temperature</b> and instead initialize its
        temperature to the phase-change temperature.</li>
        <li><b>malfHotPhaseLeakFlag</b> (default = false): This is the initial state of the
        hot-phase leak malfunction.</li>
        <li><b>malfHotPhaseLeakRate</b> (default = 0 kg/s, must >= 0): This is the initial
        leak rate of the hot-phase leak malfunction.  This only leaks the hot-phase mass when
        it is available.  If the battery mass is entirely cold-phase, i.e. <b>hotPhaseFraction</b>
        = 0.0, then this malf has no effect.  Heating the battery up to the phase-change temperature
        will then start to leak mass out, as the heat going into phase change feeds the leak with
        hot-phase mass.</li>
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
