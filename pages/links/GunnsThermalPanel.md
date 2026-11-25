<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalPanel</h1>
<img src="gunnshow/docs/shapes/GunnsThermalPanel.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsThermalSource]] with an interface to
an external radiative environment model.  It is used to distribute radiated heat onto a surface from
a radiation source (sun, light bulb, mutant nuclear puppy, etc.) across multiple nodes in a
thermal network.  Like GunnsThermalSource, this is a variable-port link, and the proportion of the
overall flux that is applied to each specific port is given in a flux-distribution-fraction array.</p>

<p>In a standard GunnsThermalSource, its mDemandedFlux input term is set directly (by the SimBus, etc).
In GunnsThermalPanel, the mIncidentHeatFluxPerArea term is set directly, and mDemandedFlux is derived
as the product of the following members:</p>
    <ul>
    <li>mIncidentHeatFluxPerArea (W/m2) : Input from an external radiative environment model.  Such
    models will vary, but an example model would take into account such sources as solar, albedo,
    and infrared radiation. The model would apply those sources against configuration data specific
    to each panel, such as position and surface normal vector in a vehicle reference frame, and then
    would publish a single W/m2 value to this link's term.</li><br>
    <li>mAbsorptivity (--) : a configuration data parameter described below (<b>absorptivity</b>).</li><br>
    <li>mSurfaceArea (m2) : a configuration data parameter described below (<b>area</b>).</li>
    </ul>
</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>This is a variable port link like [[GunnsThermalSource]], and is connected to nodes the same way.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsThermalSource]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsThermalSource]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>tuningScalar</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>fluxDistributionFractions</b>: Same as [[GunnsThermalSource]].</li>
        <li><b><a href = "http://en.wikipedia.org/wiki/Emissivity#Emissivity_and_absorptivity">absorptivity</a></b>
        (default = 0.5, must be (0-1)): Fraction of the panel's absorption of environmental radiative
        heat fluxes (the rest is reflected). This value is assumed to account for the entire optical
        spectrum, i.e. solar, infrared, earth albedo etc.</li>
        <li><b>area</b> (default = 1.0 (m2), must >= 0): Surface area of this specific panel. Assumed
        not to change, and any disruption of line-of-sight from radiation sources is assumed to be
        incorporated into the mIncidentHeatFluxPerArea term provided by the external environnment model.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>demandedFlux</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfFluxOverrideFlag</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfFluxOverrideValue</b>: Same as [[GunnsThermalSource]].</li>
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
