<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSimpleRocket</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSimpleRocket.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link is a simple model of a rocket engine, including a combustion chamber and de Laval
nozzle.  The purpose is to model total thrust, chamber pressure and combustion temperature, and flow
rate.</p>
<p>This model has many simplifying assumptions:
    <ul>
    <li>Ideal Gas.</li>
    <li>All flows are isentropic and in chemical equilibrium at all points.</li>
    <li>Unless an optional combustion model is used, inlet conditions are always assumed constant
    at the reference configuration conditions.</li>
    <li>Combustion is complete before entering the nozzle.</li>
    <li>Adiabatic, no heat transfer with the rocket walls.</li>
    <li>Backflow is not modeled; reverse pressure gradient will result in no flow.</li>
    <li>Flow is assumed attached to the nozzle wall even under grossly over-expanded flow.</li>
    </ul>
</p>
<p>The combustion can be modeled in one of two ways:
    <ul>
    <li>It can use pre-set values of the product of combustion.  It assumes that these are always
    the result of combustion, regardless of inlet conditions.</li>
    <li>It can use a dynamic combustion model that calculates the products of combustion dynamically
    based on changing inlet conditions like fuel/oxidizer ratio, temperature, chamber pressure, and
    the presense of an inert purge gas.  This option is more accurate but slower.</li>
    </ul>
</p>
<p>This link does not actually change the fluid temperature or mixture passing though it, because
it assumes that the exiting fluid is thrown away to the ambient or Ground node.  Calculation of the
products of combustion are only used in the chamber temperature and thrust calculations internally,
so we don't bother making the exhaust fluid reflect those properties in the network.</p>
<p></p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The suggested connections and local network setup are shown in the picture below. Port 0 of the
link attaches to the combustion chamber node, and Port 1 attaches to the exhaust node.</p>
<p>This rocket model will typically be used to model liquid rocket engines.  Regardless of whether
the real-world propellants would still be in the liquid or gas phases inside the combustion chamber,
the link works best if the combustion chamber node is a gas node, and you provide for the phase-change
from liquid to gas via GunnsFluidPhaseChangeConductor links for the injector plate or
further upstream.</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidSimpleRocketConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase
        (gas or liquid, but gas is recommended), and not different phases.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>throatArea</b> (default = 0.0 m2, must be > 0): This is the cross-sectional area
        of the nozzle throat.</li>
        <li><b>exitArea</b> (default = 0.0 m2, must be >= <b>throatArea</b>): This is the cross-sectional
        area of the exit plane of the nozzle bell.</li>
        <li><b>characteristicVelocity</b> (default = 0.0 m/s, must be > 0): This is the reference
        characteristic velocity of the combustion.</li>
        <li><b>combustionTemperature</b> (default = 0.0 K, must be > 0): This is the reference
        adiabatic flame temperature of the combustion.</li>
        <li><b>combustionGamma</b> (default = 0.0, must be > 1): This is the reference adiabatic
        index (ratio of specific heats) of the products of combustion.</li>
        <li><b>thrustTuning</b> (default = 1.0, must be >= 0): This is an optional tuning
        factor that scales the thrust output of the model.</li>
        <li><b>recombinationTuning</b> (default = 0.0, must be (0-1)): This is an optional tuning
        factor that scales the amount of chemical recombination that occurs in the nozzle.  This only
        applies when the optional combustion model is used (see <b>combustType</b> below).  A value
        of 1 causes full recombination, where the fluid stays in perfect equilibrium as it expands
        & cools through the nozzle.  This generally results in higher thrust.  A value of 0 causes
        no recombination and the fluid is "frozen", i.e. remaining at the same mixture as the combustion
        output.  Intermediate values can be used to scale this effect as desired.</li>
        <li><b>needsIgnition</b> (default = false): This sets whether the combustion needs an
        external ignition source to begin. True makes the model require the ignition flag to be set
        before combustion can begin.  False makes the model ignore the ignition flag and begin
        combustion any time there is flow through the rocket -- this models a hypergolic reaction.</li>
        <li><b>combustType</b> (default = CombustFactory::NONE): This is the optional combustion
        model described above.  NONE selects no combustion model, and the rocket always uses the
        constant reference combustion configuration values described above.  Any other value enables
        the specified dynamic combustion model type (i.e. CH4).</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: The blockage malfunction is not implemented in this link, and
        this term has no effect.</li>
        <li><b>malfBlockageValue</b>: The blockage malfunction is not implemented in this link, and
        this term has no effect.</li>
        <li><b>ignition</b> (default = false): This sets the initial state of the ignition input
        flag.</li>
        <li><b>combustion</b> (default = false): This sets the initial state of whether combustion
        is occuring (True) or not (False).  The combustion state can also change in run-time based
        on other model & flow conditions.</li>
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
