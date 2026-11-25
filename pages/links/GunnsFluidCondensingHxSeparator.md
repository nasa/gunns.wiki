<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidCondensingHxSeparator</h1>
<img src="images/GunnsFluidCondensingHxSeparator.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This extends [[GunnsFluidCondensingHx]], which itself extends [[GunnsFluidConductor]], with a
model of the type of condensing heat exchanger with hydrophilic coated fins, slurper bar and phase
separator typically used in a micro-gravity environment.  Whereas the base GunnsFluidCondensingHx
assumes the condensate flows away downstream and does nothing with it, this link pools the condensate
on the HX fins and moves it to the separator.  The model consists of three main components:
        <ul>
        <li><b>Condensing HX:</b> This is the [[GunnsFluidCondensingHx]] base class, which functions
        like a [[GunnsFluidHeatExchanger]] and interfaces with the thermal aspect in the same way.
        Additionally it calculates condensation rate based on water vapor concentration in the air stream,
        temperatures of the air and HX walls, and flow rates.  See [[GunnsFluidCondensingHx]] for details of
        the heat transfer and condensation calculations.  This link adds the effects of the pooled
        condensate on the HX: condensed water is removed from the air stream and pooled on the HX fins,
        where it increases the heat transfer coefficient and restricts the air flow.</li>
        <li><b>Slurper:</b> Condensation on the HX fins flows towards a slurper bar at the back of the HX
        and gets pulled inside by suction from the separator pump.  The slurper carries this liquid/
        air mixture into the separator itself.  This models the transfer rate of the liquid from the
        HX to the separator as a function of pooled mass on the HX fins and the amount of suction
        from the separator (proportional to separator spin speed).</li>
        <li><b>Separator:</b> This is a spinning drum that collects the liquid condensate towards the
        outside of the drum. The liquid is is pressurized by the centrifugal effect of the spinning
        and pumped into a water bus, whereas the air gas escapes through a gas impeller and is returned
        to the air stream.  This model works in conjunction with a
        [[GunnsFluidSeparatorLiquid]] link in the same or
        an external network.  This link sends the liquid pumped pressure & temperature of the
        condensate to the liquid bus link and receives a liquid transfer demand mass flow rate.
        The transferred liquid mass is removed from the drum. The separator can interface with a
        dynamic motor model just like a [[GunnsGasFan]] link.</li>
        </ul><p>
<p>This model doesn't track the air pulled through the slurper bar and separator, since it is always
returned to the main air stream. Thus, to the network this link appears as a single air flow path
between two nodes, from which some water vapor is removed.</p>
<p>This model can only condense water vapor (GUNNS_H2O fluid constituent).</p>
<p>Liquid water doesn't exist as a GUNNS fluid in this link; rather the liquid mass is tracked
internally in the model.  This link models evaporation of the liquid in the HX and separator when
the system is drying out.  Evaporated water is added to the air stream.</p>
<p>Unlike most other pipe & HX links, this link does not model isentropic expansion. This link can
remove and add water vapor from/to the gas stream passing through it.</p>
<p>The heat transfer, condensation and evaporation in the HX are only modeled for forward flow (Port 0
to Port 1).  Condensing heat exchangers are designed for one flow direction, so for reverse flow the
air passes through with no heat transfer or condensation.</p>
<p>The water vapor that is condensed out of the air stream is removed from the Port 1 node.  This is
done through the link's source vector, so the effect on the network pressure solution lags one pass
behind, but mass is conserved.</p>

<p>The link has these sim bus interfaces with other aspects.  See the diagram below for how they're
connected:</p>
        <ul>
        <li>Thermal aspect, one set per HX segment, same as [[GunnsFluidHeatExchanger]]:
                <ul>
                <li>Input <b>mSegmentTemperature</b>[i] (K): the HX wall temperature of each segment.</li>
                <li>Output <b>mSegmentHeat</b>[i] (W): the heat flux from the air to each segment's wall,
                including both sensible and latent heat.  When the HX is evaporating pooled water back
                into the air, the latent heat part is negative, i.e. the evaporation cools the wall, and it
                is divided evenly among the segments.</li>
                </ul></li>
        <li>Liquid aspect, with a [[GunnsFluidSeparatorLiquid]] link:
                <ul>
                <li>Output <b>mTransferPressure</b> (kPa): the pumped pressure of the condensate leaving the
                separator, equal to the Port 1 node pressure plus the separator's pumped delta-pressure.
                Write this to the GunnsFluidSeparatorLiquid's <b>mSourcePressure</b>.</li>
                <li>Output <b>mTransferTemperature</b> (K): the temperature of the condensate, equal to the
                Port 1 node temperature.  Write this to the GunnsFluidSeparatorLiquid's
                <b>mTransferTemperature</b>.</li>
                <li>Input <b>mTransferFlowRate</b> (kg/s): the condensate mass flow rate pumped out of the
                separator, from the GunnsFluidSeparatorLiquid's <b>mFlowRate</b>.</li>
                </ul></li>
        <li>Separator motor, such as a <i>TsDcPwmDynMotor</i>, same as [[GunnsGasFan]]:
                <ul>
                <li>Input <b>mWsMotorSpeed</b> (revolution/min): the motor shaft speed.</li>
                <li>Output <b>mWsMotorTorque</b> (N*m): the load torque of the separator drum on the motor
                shaft.  This is normally negative, opposing the motor.</li>
                </ul></li>
        <li>Signal aspect:
                <ul>
                <li>Output <b>mLiquidOverflow</b> (--): true when the separator drum contains more than
                <b>wsMaxCondensate</b>, for use by a liquid detection sensor, etc.</li>
                </ul></li>
        </ul>

<p>Other useful outputs are the HX condensation rate (<b>mCondensationRate</b> (kg/s), negative when
evaporating), the total heat removed from the air (<b>mTotalHeat</b> (W)), the condensate masses
pooled in the HX (<b>mHxCondensateMass</b> (kg)) and separator (<b>mWsCondensateMass</b> (kg)), the
slurper state (<b>mSlurperState</b>) and flow rate (<b>mSlurperFlowRate</b> (kg/s)), the separator drum
speed (<b>mWsDrumSpeed</b> (revolution/min)), and the separator pumped delta-pressure
(<b>mWsDeltaPressure</b> (kPa)).</p>

<p>The link has these malfunctions:</p>
        <ul>
        <li>The <b>blockage</b> malfunction, described in the input data below.</li>
        <li><b>mMalfHxDegradeFlag</b>, <b>mMalfHxDegradeValue</b> (--): from the
        [[GunnsFluidCondensingHx]] base class, this multiplies the HX heat transfer coefficient by the
        given value (limited to >= 0).  This can raise or lower the heat transfer.</li>
        <li><b>mMalfHxCondensateFlag</b>, <b>mMalfHxCondensateValue</b> (kg/s): this overrides the rate at
        which condensate pools on the HX fins with the given value.  It does not affect the amount of
        water vapor actually removed from the air, so it doesn't conserve mass.  It can be used to quickly
        fill or drain the HX for testing the slurper and separator.</li>
        </ul>


<h3><u>How To Use in GunnsDraw</u></h3>
The following diagram shows how this link can interface with other GUNNS links, for best results:
<div align=center><img src="images/GunnsFluidCondensingHxSeparatorConnections.png" alt="default_img"></div>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Both nodes must be gas phase.</li>
        <li>Water vapor (GUNNS_H2O) must be a fluid constituent in the network.</li>
        <li>As with normal conductors, try to combine conductors and this link in series
        into a single GunnsFluidCondensingHxSeparator whenever possible to reduce network node count.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul> 
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <br><li>The following terms configure the Heat Exchanger portion of the model:
                <ul>
                <li><b>hxNumSegments</b> (default = 0, must be >= 1): Same as <b>numSegments</b> in
                [[GunnsFluidCondensingHx]].</li>
                <li><b>hxDryHtc</b> (default = 0 W/K): This is the dry fin heat transfer coefficient of
                the whole heat exchanger.  This gets divided equally among all segments - segments cannot
                have their own coefficient.  This is the <b>htcCoeff0</b> term in the
                [[GunnsFluidCondensingHx]] base class.  This link sets the base class's flow-dependent
                terms to have no effect (<b>htcCoeff1</b> = 0, <b>htcExponent</b> = 1, <b>htcLimit</b> =
                1E15), so the dry heat transfer coefficient is constant with flow rate.  If you want a
                flow-dependent coefficient, you can set the <b>mHtcCoeff1</b>, <b>mHtcExponent</b> and
                <b>mHtcLimit</b> terms in this link's configuration data object from the Trick input file,
                prior to network initialization; they aren't in the GunnsDraw shape data.</li>
                <li><b>hxWetHtcFactor</b> (default = 0 1/kg): This is the contribution of condensate
                mass in the HX to the overall HX heat transfer coefficient. This can model the effect
                that wetted surface area on the HX fins has on overall heat transfer, as opposed to
                a purely dry area. This term can be set to zero if the effect is not desired.
                The total heat transfer coefficient of the HX is calculated as:<br><br>
<div align=center>UA_total = <b>hxDryHtc</b> * max(0, 1 + <b>hxWetHtcFactor</b> * HX_condensate_mass).</div><br>
                This value isn't range-checked, so a negative value can be used to model the wetted surface
                reducing the heat transfer.  The result is then also scaled by the HX degrade malfunction,
                if active.</li>
                <li><b>hxWetFlowFactor</b> (default = 0 1/kg, must >= 0): This is the effect the pooled
                condensate on the HX fins has on the air flow rate through the HX. In general there
                is a slight reduction in air flow the more condensate is pooled on the HX fins.
                This value is the fractional reduction in the link's conductivity per kilogram of
                condensate mass, so a value of 0.01 reduces conductivity by 1% per kilogram, and a value of
                1.0 will completely block the air flow at 1.0 kilogram of pooled condensate:<br><br>
<div align=center>effective_conductivity *= limit(0, 1 - <b>hxWetFlowFactor</b> * HX_condensate_mass, 1).</div><br>
                This term can be set to zero if the effect is not desired.</li>
                <li><b>hxEvaporationCoeff</b> (default = 0 kg/s/kPa, must >= 0): This controls the
                evaporation rate of water from the pooled condensate on the HX fins. Higher values
                cause more rapid evaporation.  Evaporation only happens when the HX is not condensing,
                there is pooled condensate in the HX, and there is forward air flow.  The rate is
                proportional to how far the air leaving the HX is below saturation, i.e. the difference
                between the saturation pressure of water at the air exit temperature and the partial
                pressure of water vapor in the air, so dryer & hotter air causes more rapid evaporation.
                The evaporated water is added back into the air stream, and its latent heat is removed
                from the HX segment walls.</li>
                </ul>
        <br><li>The following terms configure the Slurper portion of the model:
                <ul>
                <li><b>slurperFlowMassDry</b> (default = 0 kg, must >= DBL_EPSILON): This is the mass of liquid
                pooled on the HX fins before it will begin flowing through the slurper and into the
                separator, from an initially dry state.</li>
                <li><b>slurperFlowMassWet</b> (default = 0 kg, must >= DBL_EPSILON): This is the mass of liquid
                pooled on the HX fins before it will begin flowing through the slurper and into the
                separator, from an initially wetted state.</li>
                <li><b>slurperFlowRateRef</b> (default = 0 kg/s, must >= DBL_EPSILON): This defines the rate at
                which the condensate flows from the HX to the separator via the slurper, at the
                <b>wsReferenceSpeed</b>.  Actual flow rate varies with the separator spin speed, and
                is typically faster than the rate of condensation on the HX fins.  Thus once this flow
                starts, it can drain the HX liquid faster than new condensate is being formed, and
                eventually the pooled mass on the fins reaches zero, and flow pauses.  Typically it
                takes longer for flow to first begin when the HX is completely dried out (defined
                by <b>slurperFlowMassDry</b>), and subsequent pauses are shorter when the HX has been
                condensing ("wetted" -- <b>slurperFlowMassWet</b>). You can configure the above terms
                to control the relative length of flowing & paused cycles.  When flowing, the slurper
                flow rate is:<br><br>
<div align=center>slurper_flow_rate = <b>slurperFlowRateRef</b> * drum_speed / <b>wsReferenceSpeed</b>.</div><br></li>
                </ul>
                The slurper state changes between these states, in this order of priority:
                <ul>
                <li>FLOWING to PAUSED_WET: when the HX pooled mass reaches zero or the separator drum stops,
                and the HX is still condensing.</li>
                <li>FLOWING to PAUSED_DRY: when the HX pooled mass reaches zero or the separator drum stops,
                and the HX is not condensing.</li>
                <li>PAUSED_WET to PAUSED_DRY: when the HX pooled mass reaches zero or the separator drum
                stops, and the HX is not condensing.</li>
                <li>PAUSED_WET to FLOWING: when the HX pooled mass exceeds <b>slurperFlowMassWet</b>.</li>
                <li>PAUSED_DRY to FLOWING: when the HX pooled mass exceeds <b>slurperFlowMassDry</b>.</li>
                </ul>
                Note that the slurper can enter the FLOWING state while the drum is stopped, but its flow
                rate will be zero, and it will pause again on the next pass.
        <br><li>The following terms configure the Separator portion of the model:
                <ul>
                <li><b>wsMassExponent</b> (default = 0, must be (0.1 - 10): The pumped pressure of
                the water in the spinning separator drum is exponently proportional to the pooled mass
                by this exponent value.  First, a constant
                power curve coefficient <i>Kp</i> is initialized from these configuration parameters as:
<br><br><div align=center>Kp = <b>wsReferencePressure</b> / <b>wsReferenceSpeed</b> /
(<b>wsMaxCondensate</b> ^ <b>wsMassExponent</b>).</div><br>
                Then, the pumped delta-pressure <i>dp</i> of the liquid is calculated during run-time as
                a function of the above constant, and current drum spin speed and pooled mass as:
<br><br><div align=center>dp = Kp * drum_speed * (pooled_mass ^ <b>wsMassExponent</b>).</div><br>
                This gives you flexibility in controlling how rapidly the pumped pressure rises as
                condensate flows in from the slurper, etc.  So at the <b>wsReferenceSpeed</b> and with
                <b>wsMaxCondensate</b> in the drum, dp = <b>wsReferencePressure</b>.  The pressure output
                to the liquid aspect is the Port 1 node pressure plus dp.</li>
                <li><b>wsMaxCondensate</b> (default = 0 kg, must >= FLT_EPSILON): This is the maximum mass of
                pooled water the drum can contain before the water floods into the air outlet. When
                this happens, the model outputs a "liquid overflow" flag (<b>mLiquidOverflow</b>) for
                sensors and controllers to respond to, etc.  The model doesn't actually put the excess
                water into the air outlet; the water keeps accumulating in the drum.</li>
                <li><b>wsReferenceSpeed</b> (default = 0 rev/min, must >= FLT_EPSILON): This defines the reference
                drum spin speed for the equations detailed above.</li>
                <li><b>wsReferencePressure</b> (default = 0 kPa, must >= FLT_EPSILON): This defines the reference
                pumped delta-pressure for the equations detailed above.</li>
                <li><b>wsReferenceTorque</b> (default = 0, must <= 0): This defines the shaft torque
                the model will output to a dynamic motor model at the <b>wsReferenceSpeed</b>.  This
                simplified model of shaft torque is proportional to current drum speed as:
<br><br><div align=center>torque = <b>wsReferenceTorque</b> * drum_speed / <b>wsReferenceSpeed</b>.</div><br>
                The torque is negative because it opposes the motor.</li>
                <li><b>wsDriveRatio</b> (default = 0, must >= 0): Similar to <b>driveRatio</b> in
                [[GunnsGasFan]], this is the gear ratio of motor speed to drum speed: drum_speed =
                motor_speed / <b>wsDriveRatio</b>.  A value of zero disconnects the drum from the motor,
                so the drum speed (<b>mWsDrumSpeed</b>) isn't updated from the motor and you can set it
                manually, such as for tuning.  The link issues a health & status warning every pass while
                the drum is disconnected.  Note the GunnsDraw shape defaults this to 0, so you'll normally
                want to change it, i.e. to 1 for a direct drive.</li>
                <li><b>wsEvaporationCoeff</b> (default = 0 kg/s/kPa, must >= 0): Similar to
                <b>hxEvaporationCoeff</b>, except this pertains to the pooled water in the separator
                drum, and it uses the air conditions at the HX exit.  This evaporation happens whenever
                there is forward air flow.  As a simplification, since it is normally a negligible amount,
                the evaporated water is not added back into the air, so this doesn't conserve mass.</li>
                </ul>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].
        This malfunction blocks the main air flow path through the HX. It does not affect condensate
        flow through the slurper or pumped from the separator.</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>wallTemperature</b> (default = 0 K, must be >= FLT_EPSILON): Same as <b>wallTemperature</b>
        in [[GunnsFluidCondensingHx]].  This is the initial wall temperature of all HX segments, and is
        normally overwritten by the thermal aspect via the sim bus.  Note the GunnsDraw shape default of 0
        fails initialization, so you must set this.</li>
        <li><b>wsMotorSpeed</b> (default = 0 revolution/min, must be >= 0): Same as <b>motorSpeed</b> in
        [[GunnsGasFan]], this is the initial motor shaft speed for the water separator.  This is normally
        overwritten by the motor model via the sim bus.</li>
        <li><b>wsCondensateMass</b> (default = 0 kg, must >= 0): This is the initial pooled liquid
        mass in the water separator.</li>
        <li><b>hxCondensateMass</b> (default = 0 kg, must >= 0): This is the initial pooled liquid
        mass in the heat exchanger.</li>
        <li><b>transferFlowRate</b> (default = 0 kg/s): This is the initial flow rate of liquid being
        pumped out of the separator, and is normally overwritten by the liquid aspect via the sim bus.
        Values are positive for water leaving the separator.  As a simplification, negative values (backflow
        into the separator) are ignored.</li>
        <li><b>slurperState</b> (default = GunnsFluidCondensingHxSeparator::PAUSED_DRY): This is the
        initial flowing state of the slurper. When set to FLOWING, the sluper is actively flowing at
        the start of the run.  When in PAUSED_DRY,
        the HX must pool <b>slurperFlowMassDry</b> mass of condensate before the sluper will resume
        flowing. Similarly, PAUSED_WET must pool <b>slurperFlowMassWet</b> mass before flow will
        resume.</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Health & Status Warning: limited segment temperature to valid range</b>:
        This message indicates that the HX segment has a wall temperature that is out of range.
        Since the segment temperature usually comes from a thermal aspect, this will usually be due
        to the coolant loop being too hot or too cold, due to tuning or heat balance issues.  Most
        often this will occur at the lower temperature range, as condensing heat exchangers try to
        get as close to the freezing point of water as possible without actually freezing, to
        condense the most water. The valid range is (273.15-572.999) K to avoid this message.  This check
        is only done on segments that are condensing, and the limited temperature is only used for the
        condensation calculation.</li>
        <li><b>Health & Status Warning: separator drum is disconnected from motor</b>: The
        <b>wsDriveRatio</b> is zero, so the drum speed isn't driven by the motor speed.  Set
        <b>wsDriveRatio</b> > 0 unless you intend to control the drum speed manually.</li>
        <li><b>Condensate never leaves the HX</b>: The slurper only flows when the separator drum is spinning,
        so check that the motor model is writing a non-zero speed to <b>mWsMotorSpeed</b> and that
        <b>wsDriveRatio</b> > 0.  Also, from the PAUSED_DRY state, the HX must first pool more than
        <b>slurperFlowMassDry</b> of condensate, which may take a long time at low condensation rates.</li>
        <li><b>Liquid overflow</b>: <b>mLiquidOverflow</b> is set when the separator drum holds more than
        <b>wsMaxCondensate</b>.  This happens when the condensate isn't pumped out of the separator fast
        enough.  Check the connection and flow rate of the [[GunnsFluidSeparatorLiquid]] link in the
        liquid network, and that its flow rate is written back to <b>mTransferFlowRate</b>.</li>
        <li><b>Mass isn't conserved between the gas & liquid networks</b>: Besides the separator
        evaporation and the condensate malfunction described above, if the liquid side demands more flow
        than the separator drum contains, the drum empties and the extra liquid is created in the liquid
        network.  Realistically gas would flow into the liquid side, but this isn't modeled.</li>
        <li><b>Initialization errors</b>: In addition to the [[GunnsFluidCondensingHx]] checks (GUNNS_H2O
        must be in the network, <b>hxNumSegments</b> >= 1, <b>wallTemperature</b> >= FLT_EPSILON), the link
        throws an initialization exception for any configuration or input value outside the ranges given
        above.  Note that many of the GunnsDraw shape's default values of 0 are invalid, including
        <b>slurperFlowMassDry</b>, <b>slurperFlowMassWet</b>, <b>slurperFlowRateRef</b>,
        <b>wsMassExponent</b>, <b>wsMaxCondensate</b>, <b>wsReferenceSpeed</b> and
        <b>wsReferencePressure</b>, so these must all be set.</li>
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
