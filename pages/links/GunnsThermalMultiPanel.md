<!DOCTYPE html>
<html>
<body>

<h1>GunnsThermalMultiPanel</h1>
<img src="gunnshow/docs/shapes/GunnsThermalMultiPanel.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This is a variant of [[GunnsThermalPanel]].  Like GunnsThermalPanel,
this link extends [[GunnsThermalSource]] with an interface to
an external radiative environment model.  This varies from GunnsThermalPanel in a few key ways:</p>
    <ul>
    <li>This link supports up to 5 independent radiant sources on the panel, each with their own
    absorptivity, incident flux and view scalar.  Hence the "Multi" in this link's name.
    We picked 5 because we figure the most typical sources would be:
        <ul>
        <li>Solar,</li>
        <li>Planetary albedo: same spectra as solar but comes from a different direction and therefore
        has a different view scalar,</li>
        <li>Planetary infra-red: different spectra and direction from both Solar and the planetary
        albedo,</li>
        <li>Other body albedo: such as a moon or other vehicle, etc.,</li>
        <li>Other body infra-red,</li>
        </ul>
    ...but you can use whatever sources you want -- these are just ideas.</li><br> 
    <li>mIncidentFlux (W/m2) : is renamed from GunnsThermalPanel's mIncidentHeatFluxPerAreaInput,
    but otherwise means the same thing.  This is an array of size [5], so that all radiant sources
    can have different incident flux magnitudes.</li><br>
    <li>mAbsorptivity (--) : also an array of size [5], since radiant sources can have different
    spectra, and materials absorb radiation differently at different frequencies.  For instance,
    spacecraft thermal radiators absorb very small amounts of sunlight but a large portion of
    infra-red.  These values should always be within (0-1)</li><br>
    <li>mViewScalar (--) : this is an array of size [5] and provides an additional scaling capability
    for each radiant source.  This is meant to accomodate attenuation of the absorbed flux due to
    things like panel facing, occultation, etc.  These values should always be within (0-1).</li> 
    </ul>
</p>


<h3><u>How To Use in GunnsDraw</u></h3>

<p>This is a multi-port link like [[GunnsThermalSource]], and is connected to nodes the same way.</p>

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
        <li><b><a href = "http://en.wikipedia.org/wiki/Emissivity#Emissivity_and_absorptivity">absorptivity0</a></b>
        (default = 0.0, must be (0-1)): This is the absorptivity to the 0th radiant source spectra.
        This is just like <b>absorptivity</b> in 
        [[GunnsThermalPanel]] except this doesn't
        have to account for the entire optical spectrum; instead it is meant to be specific to the
        spectra of the 0th radiant source.</li>
        <li><b>absorptivity1</b>: Same as <b>absorptivity0</b> but for the 1st radiant source spectra.</li>
        <li><b>absorptivity2</b>: Same as <b>absorptivity0</b> but for the 2nd radiant source spectra.</li>
        <li><b>absorptivity3</b>: Same as <b>absorptivity0</b> but for the 3rd radiant source spectra.</li>
        <li><b>absorptivity4</b>: Same as <b>absorptivity0</b> but for the 4th radiant source spectra.</li>
        <li><b>surfaceArea</b>: Same as <b>area</b> in
        [[GunnsThermalPanel]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>demandedFlux</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfFluxOverrideFlag</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>malfFluxOverrideValue</b>: Same as [[GunnsThermalSource]].</li>
        <li><b>viewScalar0</b> (default = 0.0, must be (0-1)): This is the initial view attenuation of
        the incident radiation from the 0th radiant source due to view angle and occultation, etc.</li>
        <li><b>viewScalar1</b>: Same as <b>viewScalar0</b> but for the 1st radiant source.</li>
        <li><b>viewScalar2</b>: Same as <b>viewScalar0</b> but for the 2nd radiant source.</li>
        <li><b>viewScalar3</b>: Same as <b>viewScalar0</b> but for the 3rd radiant source.</li>
        <li><b>viewScalar4</b>: Same as <b>viewScalar0</b> but for the 4th radiant source.</li>
        <li><b>incidentFlux0</b> (default = 0.0 (W/m2), must >= 0): This is the initial ambient flux
        from the 0th radiant source at the panel's location.</li>
        <li><b>incidentFlux1</b>: Same as <b>incidentFlux0</b> but for the 1st radiant source.</li>
        <li><b>incidentFlux2</b>: Same as <b>incidentFlux0</b> but for the 2nd radiant source.</li>
        <li><b>incidentFlux3</b>: Same as <b>incidentFlux0</b> but for the 3rd radiant source.</li>
        <li><b>incidentFlux4</b>: Same as <b>incidentFlux0</b> but for the 4th radiant source.</li>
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
