# GunnsFluidMetabolic3

<img width="80" height="80" alt="image" src="https://github.com/user-attachments/assets/cb8078b7-7e89-4cbc-b134-9b1852a6b18d" />

## Background

This is an improved version of [[GunnsFluidMetabolic2]]. The improvements include:

- **Updated baseline values** from the revised NASA/TP-2015-218570/REV2 "Life Support Baseline Values and Assumptions Document", Michael K. Ewert, et al., February 2022. This revision provides more accurate metabolic rates based on updated research and testing.

- **Expanded crew activity states** with finer granularity for exercise types. Refer to Table 3.25 of the above reference. The new states are:
  - **NOMINAL**: same as [[GunnsFluidMetabolic2]].
  - **SLEEP**: same as [[GunnsFluidMetabolic2]].
  - **RECOVERY_0**: 0-15 minutes post-exercise (same as [[GunnsFluidMetabolic2]]).
  - **RECOVERY_1**: 15-30 minutes post-exercise (same as [[GunnsFluidMetabolic2]]).
  - **RECOVERY_2**: 30-45 minutes post-exercise (same as [[GunnsFluidMetabolic2]]).
  - **RECOVERY_3**: 45-60 minutes post-exercise (same as [[GunnsFluidMetabolic2]]).
  - **AEROBIC_0**: NEW - 0-15 minutes of aerobic exercise at 75% VO2max. This replaces the old EXERCISE_0 state with more specific aerobic exercise modeling.
  - **AEROBIC_1**: NEW - 15-30 minutes of aerobic exercise at 75% VO2max. This replaces the old EXERCISE_1 state.
  - **RESISTIVE_0**: NEW - 0-15 minutes of resistive exercise.
  - **RESISTIVE_1**: NEW - 15-30 minutes of resistive exercise.
  - **RESISTIVE_2**: NEW - 30-45 minutes of resistive exercise.
  - **RESISTIVE_3**: NEW - 45-60 minutes of resistive exercise.

- **Distinction between aerobic and resistive exercise**: The previous versions combined all exercise into a single category. This version separates aerobic (cardiovascular) and resistive (strength training) exercise, each with different metabolic profiles based on the updated BVAD data.

- **Same trace contaminant support** as [[GunnsFluidMetabolic2]]: Can output trace contaminants given by Table 4.3 of the updated reference. All are optional and each will only be output to the network if it is present as a fluid constituent or Trace Compound type in the network. CH4, H2, CO and NH3 can be either a fluid constituent or a Trace Compound or both. If both are present, the model outputs to both types.

- **Improved flow computation**: Uses the updated `step()`, `computeFlows()`, and `transportFlows()` methods for better integration with the GUNNS solver, providing more accurate and stable metabolic effects.

Note that although a timeline between states is implied in the above state definitions, this link doesn't automatically change between states, and the user or an external model is still required to transition crew members between states using the `transition()` method.

## How To Use in GunnsDraw

Connect this link in the same way you connect [[GunnsFluidMetabolic]] and [[GunnsFluidMetabolic2]].

**Port Connection Rules** (These are limitations on the port connection to nodes that the link enforces in run-time):

- **Port 0** must connect to Ground. This port is optional. If not drawn in GunnsDraw, GunnsDraw will automatically connect it to the Ground node.
- **Port 1** must not connect to Ground.

**Other Rules** (These are extra rules you should always try to follow):

- Same as [[GunnsFluidMetabolic]] and [[GunnsFluidMetabolic2]].
- The attached node should have some volume, for best results. The smaller the volume, the more rapidly CO2 & heat build up, etc. Without ventilation, this can lead to unrealistic values because the link does not model crew death or vary the metabolic rates in response to the node conditions.

## Configuration Data Parameters

This link has no configuration data parameters. This is a simplification over [[GunnsFluidMetabolic]] and consistent with [[GunnsFluidMetabolic2]] as a convenience to the user. The link hard-codes the baseline values from the updated NASA/TP-2015-218570/REV2 documentation (Table 3.25 for primary metabolic rates and Table 4.3 for trace contaminants). These values can be overridden during run-time if necessary by directly modifying the link's rate arrays.

## Input Data Parameters

- **malfBlockageFlag**: Same as [[GunnsFluidMetabolic]] and [[GunnsFluidMetabolic2]].
- **malfBlockageValue**: Same as [[GunnsFluidMetabolic]] and [[GunnsFluidMetabolic2]].
- **flowDemand**: Same as [[GunnsFluidMetabolic]] and [[GunnsFluidMetabolic2]].
- **nNominal** (default = 0, must be >= 0): This is the initial number of crew members in the NOMINAL state.
- **nSleep** (default = 0, must be >= 0): This is the initial number of crew members in the SLEEP state.
- **nRecovery0** (default = 0, must be >= 0): This is the initial number of crew members in the RECOVERY_0 state.
- **nRecovery1** (default = 0, must be >= 0): This is the initial number of crew members in the RECOVERY_1 state.
- **nRecovery2** (default = 0, must be >= 0): This is the initial number of crew members in the RECOVERY_2 state.
- **nRecovery3** (default = 0, must be >= 0): This is the initial number of crew members in the RECOVERY_3 state.
- **nAerobic0** (default = 0, must be >= 0): This is the initial number of crew members in the AEROBIC_0 state.
- **nAerobic1** (default = 0, must be >= 0): This is the initial number of crew members in the AEROBIC_1 state.
- **nResistive0** (default = 0, must be >= 0): This is the initial number of crew members in the RESISTIVE_0 state.
- **nResistive1** (default = 0, must be >= 0): This is the initial number of crew members in the RESISTIVE_1 state.
- **nResistive2** (default = 0, must be >= 0): This is the initial number of crew members in the RESISTIVE_2 state.
- **nResistive3** (default = 0, must be >= 0): This is the initial number of crew members in the RESISTIVE_3 state.

## Common Problems

N/A

## References

- NASA/TP-2015-218570/REV2 "Life Support Baseline Values and Assumptions Document", Michael K. Ewert, et al., February 2022