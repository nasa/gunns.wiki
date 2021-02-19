<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidEqConductor</h1>
<img src="gunnshow/docs/shapes/GunnsFluidEqConductor.png" alt="default_img">

<h3><u>Background</u></h3>
<p><b>Note:</b> this link has been obsoleted by the [[GunnsFluidDistributedIf]] link.  We recommend using that link instead.</p>
<p>In general, splitting a fluid circulation loop (such as a coolant or ventilation loop) across 2 GUNNS networks
makes for a very unstable interface, particularly for liquid loops.  This link allows such a split to be stable.
Use this link on the pump/fan-side of the interface in lieu of 2 GunnsFluidExternalSupply links.
The external section can also be connected to other EqConductors, allowing multiple pumps access to the same section
(although only one such interface can be open at a time).</p>
<p>This class represents a portion of an external network as a single conductor within
the local network.  <i>Historical perspective: this is the same concept as the sub-network from legacy SSTF's PFN.</i>
This is intended to allow fluid loops to be split across two
networks, with the pump/fan in the local network and a portion of the loop path in the
external network.  This link interfaces with two [[GunnsFluidExternalDemand]] links in the
external network, which are at the end points of the represented loop section.  This
link acts like the two GunnsFluidExternalSupply links that the Demand links would
normally interface with.  This link supplies pressure and fluid properties of the
local nodes to the ExternalDemands, and receives demanded flux from them.</p>
<p>This creates the same flow and pressure drop across this link that the resulting
external network section would experience if it were in place of this link.  The
external section can be either gas or liquid (but not both), can leak out, and can
change the fluid temperature.  The external section can contain any number of nodes
and a mix of parallel and series flow paths.  Pressure & flow can go in either
direction.  This link assumes that any difference between inlet & outlet flux demands
are due to leaks from the external section.  An equal leak mass is removed from the
local network, as if it were leaking out through the external section.</p>
</p>

<h3><u>How To Use in GunnsDraw</u></h3>
<p>This picture shows how to hook up the GunnsFluidEqConductor in the local network and the GunnsFluidExternalDemand links
in the external network and the simbus interfaces between the networks:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidEqConductorAspect.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Ports 0 and 1 cannot connect to the same non-Ground node.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        <li>The external section must have no active capacitance, potential sources, or flow sources.</li>
        <li>The external section must not change the fluid mixture.</li>
        <li>The external section must not have flow enter into it from other links besides the two demand links.</li>
        <li>If the external section can be connected to multiple EqConductors, it must only be open to one set of demand links at a time.
        Valves, jumpers, etc can be used to control which set of demand links is connected.</li>
        <li>The external section must reside entirely within one network, in other words the 2 external demand links can't be in separate networks.</li>
        <li>This link does not support demanded mass flow (kg/s), so the external demand links must send demanded flux as kg*mol/s.</li>
        <li>The external network must have the same fluid constituents as the local network and in the same order.
        Unlike the GunnsFluidExternalSupply link, this link cannot deal with differing or re-ordered fluid constituents.</li> 
        <li>The external network must update at the same frequency as the local network.</p></li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
	<ul>
	<li><b>useNetworkCapacitance</b> (default = false): Setting this true may help improve the stability of
	the interface with the external demand links in some cases.  Setting this true causes this link to output its 2 port node
	network capacitances to the external demand links for use in their supply capacitance filters (see the
	[[GunnsFluidExternalDemand]] help page on how to make use of this).  Use simbus to send this link's mPort0SupplyCapacitance
	and mPort1SupplyCapacitance simbus output terms to the external demand links' mSupplyCapacitance
	simbus input terms.  Setting this term false causes the node network capacitances to not be
	calculated and the external demands will not use their mSupplyCapacitance values.  <font color="red">NOTE:</font>
	setting the term true and using this capability causes the GUNNS solver to use a small amount of extra
	CPU each pass when solving this network, so this capability should be used sparingly.</li>
	</ul>
	
<p><b>Input Data Parameters:</b></p>
	<ul>
	<li>N/A</li>
	</ul>
</p>


<h3><u>Common Problems</u></h3>
<p>
	<ul>
	<li><b>Pressure/flow oscillations:</b> The most common problem will be an oscillation in the node pressures and
	flow rates.  <ul>
        	<li>First, make sure all of the limitations detailed above in the Background section are met.</li>
        	<li>Tune the external flow path such that it creates the correct flow rate for the correct delta-pressure across it.
        	This is very important - if the effective conductivity of the external flow path is unrealistically high, it
        	can exacerbate the instability.  By creating a bottle-neck somewhere in the external network, this raises the
        	delta-pressure required across the section to create the same flow, and this is easier for the EqConductor to handle.</li>
        	<li>Rule out that the oscillation is coming from the local network.  The EqConductor's mEffectiveConductivity term
        	will be oscillating.  Find the approximate mid-point of the oscillating mEffectiveConductivity.
        	Using the user port commands in the links, temporarily replace the EqConductor with a spare regular GunnsFluidConductor
        	(or add a new one in the drawing - but it helps to keep spare conductors in the network for things like this)
        	and set its mMaxConductivity to the recorded mEffectiveConductivity from the EqConductor.  You've now replaced
        	the EqConductor with a regular conductor with approximately the same conductivity.  If the pressure & flow
        	through this conductor are still oscillating, then there is something else in your network causing the problem.</li>
        	<li>Turn on this EqConductor link's <b>useNetworkCapacitance</b> flag and hook up the supply capacitance terms to the external
        	demands as shown. See the [[GunnsFluidExternalDemand]] help page for more info.</li>
        	<li>As a last resort, reduce the conductivity of the external flow path further by introducing a blockage of some kind, or
        	tuning the flow bottle-neck to a smaller conductivity.  Depending on your accuracy requirements, you may be able to live
        	with a higher delta-pressure across the section in order to get stable flow.</li>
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
