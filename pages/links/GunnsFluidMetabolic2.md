<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidMetabolic2</h1>
<img src="gunnshow/docs/shapes/GunnsFluidMetabolic2.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This is an improved version of [[GunnsFluidMetabolic]].  The
improvements include:
    <ul>
    <li>More up-to-date values for the metabolic rates of various gas constituents & heat, from:
    NASA/TP-2015-218570 "Life Support Baseline Values and Assumptions Document", M.S. Anderson,
    et al., March 2015,</li>
    <li>Finer control of individual constituent rates during run-time,</li>
    <li>Adds more crew activity states.  Refer to Table 3.22 of the above reference. Note that
    although a timeline between states is implied in the above state definitions, this link doesn't
    automatically change between states, and the user or an external model is still required to
    change states.  The new states are:
        <ul>
        <li>NOMINAL: same as [[GunnsFluidMetabolic]].</li>
        <li>SLEEP: same as [[GunnsFluidMetabolic]].</li>
        <li>RECOVERY_0: the old RECOVERY state is replaced by 4 different states for different
        times from the end of an exercising state.  RECOVERY_0 is for 0-15 minutes post-exercise at
        75% VO<sub>2</sub>max.</li>
        <li>RECOVERY_1: 15-30 minutes post-exercise.</li>
        <li>RECOVERY_2: 30-45 minutes post-exercise.</li>
        <li>RECOVERY_3: 45-60 minutes post-exercise.</li>
        <li>EXERCISE_0: the old "Exercise" state is replaced by 2 different state for different
        times from he start of exercising.  EXERCISE_0 is for 0-15 minutes from starting exercise at
        75% VO<sub>2</sub>max.</li>
        <li>EXERCISE_1: 15-30 minutes from start of exercise.</li>
        </ul></li>
    <li>Can output the trace contaminants given by Table 4.4 of the above reference.  All are
    optional and each will only be output to the network if it is present as a fluid constituent or
    Trace Compound type in the network.  CH4, H2, CO and NH3 can be either a fluid constituent or a
    Trace Compound or both.  If both are present, the model outputs to both types.</li>
    </ul>
</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>Connect this link in the same way you connect [[GunnsFluidMetabolic]].</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Port 0 must connect to Ground.  This port is optional.  If not drawn in GunnsDraw, GunnsDraw will automatically connect it to the Ground node.</li>
        <li>Port 1 must not connect to Ground.</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidMetabolic]].</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li>This link has no configuration data parameters.  This is a simplification over
        [[GunnsFluidMetabolic]] as a convenience to the user.
        Whereas the original GunnsFluidMetabolic link requires you to enter the default metabolic
        rates of O2, CO2, etc, this link hard-codes the baseline values from the NASA documentation.
        They can be overridden during run-time if necessary.</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidMetabolic]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidMetabolic]].</li>
        <li><b>flowDemand</b>: Same as [[GunnsFluidMetabolic]].</li>
        <li><b>nNominal</b>: Same as [[GunnsFluidMetabolic]].</li>
        <li><b>nSleep</b>: Same as [[GunnsFluidMetabolic]].</li>
        <li><b>nRecovery0</b> (default = 0, must be >= 0): This is the initial number of crew members
        in the RECOVERY_0 state.</li>
        <li><b>nRecovery1</b> (default = 0, must be >= 0): This is the initial number of crew members
        in the RECOVERY_1 state.</li>
        <li><b>nRecovery2</b> (default = 0, must be >= 0): This is the initial number of crew members
        in the RECOVERY_2 state.</li>
        <li><b>nRecovery3</b> (default = 0, must be >= 0): This is the initial number of crew members
        in the RECOVERY_3 state.</li>
        <li><b>nExercise0</b> (default = 0, must be >= 0): This is the initial number of crew members
        in the EXERCISE_0 state.</li>
        <li><b>nExercise1</b> (default = 0, must be >= 0): This is the initial number of crew members
        in the EXERCISE_1 state.</li>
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
