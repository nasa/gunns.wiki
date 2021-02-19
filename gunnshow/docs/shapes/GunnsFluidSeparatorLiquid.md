<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidSeparatorLiquid</h1>
<img src="gunnshow/docs/shapes/GunnsFluidSeparatorLiquid.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This extends [[GunnsFluidPotential]] with the liquid network
side for a gas-liquid separator.
This link works in conjunction with either a 
[[GunnsFluidCondensingHxSeparator]] or a
[[GunnsFluidSeparatorLiquid]] link in the same or
an external network.
This link represents creates a pressure source of liquid in the network.
The liquid pressure and temperature values come from the gas-side link. The flow rates resulting from
the network solution is sent back to the gas-side link as the pumped liquid demand.
<p>This link supports the GUNNS_WATER and GUNNS_AMMONIA liquid types; however the gas-side links
only work with water vapor.</p>
<p>This link is for liquids only so does not model isentropic expansion. This link does not model
heat transfer with pipe walls and it does not modify the fluid mixture.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
See [[GunnsFluidCondensingHxSeparator]] and
[[GunnsFluidSeparatorLiquid]] for diagrams showing how
this link interfaces with those gas-side links.

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to the network Ground node. This port is optional.  If not drawn, GunnsDraw will automatically connect it to the Ground node.</li>
        <li>Port 1 must connect to a non-Ground liquid node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Only liquid types GUNNS_WATER and GUNNS_AMMONIA are supported, so one of these should be
        a fluid constituent in the network.</li>
        <li>As with normal conductors, try to combine conductors and this link in series
        into a single GunnsFluidSeparatorLiquid whenever possible to reduce network node count.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul> 
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: This term is not used by this link so can be left zero.</li>
        <li><b>liquidType</b> (default = FluidProperties::NO_FLUID, must = FluidProperties::WATER or
        FluidProperties::AMMONIA): This is the liquid constituent to be pumped into the liquid network,
        and should correspond to the vapor type being separated from the gas-side network.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].
        This malfunction blocks the liquid flow path through the link. It can be used to reduce the
        pumped liquid transfer rate from the gas separator side to the liquid side.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>sourcePressure</b>: Same as [[GunnsFluidPotential]].
        This is the initial pumped pressure from the gas side, and is normally overwritten by values
        from the gas side link in run-time.</li>
        <li><b>transferTemperature</b> (default = 0 K, must b >= 0): This is the initial temperature
        of the liquid being transferred from the gas side, and is normally overwritten by values
        from the gas side link in run-time.</li>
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
