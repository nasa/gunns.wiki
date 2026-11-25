<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluid3WayValve</h1>
<img src="gunnshow/docs/shapes/GunnsFluid3WayValve.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link models a 3-port valve.  It has 3 ports - two inputs
and an exit.  The link models the two flow paths of the inputs to the exit like a "V"
shape, where the tops of the V are the input ports and the vertex is the exit port.
Inputs A (Port 0) and B (Port 1) each flow to the exit (Port 2), but not directly between each other.  The node
attached to the exit port is where the A & B flow paths mix.  Flow can go in either
direction in each path independently of the other, based on the relative pressures at
all three ports.  Flow is defined positive going from an input port to the exit, and
negative going from the exit port to an input port.</p>
<p>This class embeds two normal [[GunnsFluidValve]]s to represent the
two flow paths.  A single overall 3-way valve position governs the relative positions of both GunnsFluidValves.
The 3-way position can be defined relative to either path A or B (default A), and the other
path's position is calculated such that (path A position) + (path B position) = 1.
Intermediate positions partially open both paths, allowing both paths to flow and mix
to or split from the exit.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The picture illustrates how the 3-way valve is hooked up in a network, and its equivalence to the
two embedded GunnsFluidValves:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluid3WayValveConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>No two ports may connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>positionPathB</b> (default = false): This flag configures whether the 3-way position
        value (0-1) is relative to the path A valve or the path B valve.  The default value of false
        configures relative to path A, so the 3-way position goes to path A (0 = closed) and 1 minus
        the 3-way position goes to path B (1 = open).  Setting this flag true flips it the other way,
        so the 3-way position would go to path B, and 1 minus the 3-way position would go to path A.</li>
        <li><b>maxConductivityA</b>: Same as [[GunnsFluidConductor]].
        This is the <b>maxConductivity</b> term for the path A GunnsFluidValve.</li>
        <li><b>maxConductivityB</b>: Same as [[GunnsFluidConductor]].
        This is the <b>maxConductivity</b> term for the path B GunnsFluidValve.</li>
        <li><b>expansionScaleFactorA</b>: Same as [[GunnsFluidConductor]].
        This is the <b>expansionScaleFactor</b> term for the path A GunnsFluidValve.</li>
        <li><b>expansionScaleFactorB</b>: Same as [[GunnsFluidConductor]].
        This is the <b>expansionScaleFactor</b> term for the path B GunnsFluidValve.</li>
        <li><b>thermalLengthA</b>: Same as [[GunnsFluidValve]].
        This is the <b>thermalLength</b> term for the path A GunnsFluidValve.</li>
        <li><b>thermalLengthB</b>: Same as [[GunnsFluidValve]].
        This is the <b>thermalLength</b> term for the path B GunnsFluidValve.</li>
        <li><b>thermalDiameterA</b>: Same as [[GunnsFluidValve]].
        This is the <b>thermalDiameter</b> term for the path A GunnsFluidValve.</li>
        <li><b>thermalDiameterB</b>: Same as [[GunnsFluidValve]].
        This is the <b>thermalDiameter</b> term for the path B GunnsFluidValve.</li>
        <li><b>surfaceRoughnessA</b>: Same as [[GunnsFluidValve]].
        This is the <b>surfaceRoughness</b> term for the path A GunnsFluidValve.</li>
        <li><b>surfaceRoughnessB</b>: Same as [[GunnsFluidValve]].
        This is the <b>surfaceRoughness</b> term for the path B GunnsFluidValve.</li>
        <li><b>nonMixingBand</b> (default = 0, must be >=0 and < 1): A non-zero value here enables
        an optional non-mixing behavior.  It defines a band of position values, centered on 0.5,
        within which both flow paths A & B are blocked.  This allows modeling "non-mixing" 3-way
        valves.  The default behavior, when this value is zero, models mixing 3-way valves.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>position</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>wallTemperatureA</b>: Same as [[GunnsFluidValve]].
        This is the <b>wallTemperature</b> term for the path A GunnsFluidValve.</li>
        <li><b>wallTemperatureB</b>: Same as [[GunnsFluidValve]].
        This is the <b>wallTemperature</b> term for the path B GunnsFluidValve.</li>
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
