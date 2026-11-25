<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidMetabolic</h1>
<img src="gunnshow/docs/shapes/GunnsFluidMetabolic.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidSource]] with a model of human
metabolic effects on the fluid in a node. The link models O2 consumption, H2O vapor and CO2
exhalation, and body heat production. There are 4 states of human activity: nominal, sleep, exercise,
and recovery.  For each state, the link can contain any fractional number of humans, allowing for a mix
of people in various states within the same cabin module.  For instance, you could have 2 crew sleeping,
1.5 exercising, 2.5 recovering, etc.  The fractional numbers allow fine-tuning of the effects for
crew with differing metabolic rates.
</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>The typical connection of this link is shown here.  The link is usually connected to a crewed
cabin volume node:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidMetabolicExample.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to Ground.  This port is optional.  If not drawn in GunnsDraw, as shown in the example above, GunnsDraw will automatically connect it to the Ground node.</li>
        <li>Port 1 must not connect to Ground.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>The attached node should have some volume, for best results.  The smaller the volume,
        the more rapidly CO2 & heat build up, etc.  Without ventilation, this can lead to unrealistic
        values because the link does not model crew death or vary the metabolic rates in response to
        the node conditions.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>consumptionRateO2</b> (default = 0 kg/s, must be >= 0): This defines the mass consumption
        rate of O2 per crew member in the nominal state.</li>
        <li><b>productionRateCO2</b> (default = 0 kg/s, must be >= 0): This defines the mass production
        rate of CO2 per crew member in the nominal state.</li>
        <li><b>productionRateH2O</b> (default = 0 kg/s, must be >= 0): This defines the mass production
        rate of H2O vapor per crew member in the nominal state.</li>
        <li><b>productionRateHeat</b> (default = 0 W, must be >= 0): This defines the body heat production
        rate per crew member in the nominal state.</li>
        <li><b>sleepScaleFactor</b> (default = 0, must be (0-1)): This sets the ratio of the metabolic
        rates of the sleep state relative to the nominal state.</li>
        <li><b>recoveryScaleFactor</b> (default = 0, must be >= 1): This sets the ratio of the metabolic
        rates of the recovery state relative to the nominal state.</li>
        <li><b>exerciseScaleFactor</b> (default = 0, must be >= <b>recoveryScaleFactor</b>): This
        sets the ratio of the metabolic rates of the exercise state relative to the nominal state.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b> (default = false): Initial state of the blockage malfunction activation flag.
        This malfunction reduces the actual metabolic rates added to the node.
        </li>
        <li><b>malfBlockageValue</b> (default = 0, must be (0-1)): Initial state of the blockage malfunction activation value.
        A value of 0.0 is the same as no malfunction at all, and 1.0 completely zeroes all metabolic effects on the node.</li>
        <li><b>flowDemand</b>: This term is not used by this link.</li>
        <li><b>nNominal</b> (default = 0, must be >= 0): This is the initial number of crew members in the nominal state.</li>
        <li><b>nSleep</b> (default = 0, must be >= 0): This is the initial number of crew members in the sleep state.</li>
        <li><b>nRecovery</b> (default = 0, must be >= 0): This is the initial number of crew members in the recovery state.</li>
        <li><b>nExercise</b> (default = 0, must be >= 0): This is the initial number of crew members in the exercise state.</li>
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
