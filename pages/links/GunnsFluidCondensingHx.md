# GunnsFluidCondensingHx

<img width="104" height="82" alt="image" src="https://github.com/user-attachments/assets/746f6713-9d47-4804-9f21-359baa5ab4b3" />

## Background

This link extends [[GunnsFluidConductor]] with a model of a condensing heat exchanger. It functions similarly to [[GunnsFluidHeatExchanger]] by providing convective heat flux between the pipe wall and the fluid passing through it, with heat transfer computed for multiple segments along the length of the flow. However, this link adds the critical capability to condense water vapor out of the bulk gas flow.

The key features of this link include:

- **Multi-segment heat transfer**: Like [[GunnsFluidHeatExchanger]], this link divides the heat exchanger into configurable segments, each with its own wall temperature. The exit of one segment leads into the next segment. Unlike [[GunnsFluidHeatExchanger]], all segments share the same heat transfer coefficient (see below).

- **Water vapor condensation**: This link calculates the condensation rate of water vapor (GUNNS_H2O) based on:
  - Water vapor concentration in the air stream
  - Temperatures of the air and HX walls
  - Flow rates
  - Dewpoint calculations

- **Latent heat of condensation**: The model accounts for both sensible heat (temperature change) and latent heat (phase change) when condensation occurs.

- **Flow-dependent heat transfer coefficient**: The heat transfer coefficient can vary with flow rate using a configurable power-law relationship.

**Important Notes:**

- This link **only condenses water vapor** (GUNNS_H2O gas constituent must be present in the network).
- Condensed water is **not pooled** on the HX fins. The condensate is assumed to flow downstream immediately, as if the fins have a hydrophobic coating. The link only calculates the instantaneous condensation rate.
- If you need a model that pools condensate on the fins and includes a phase separator, use [[GunnsFluidCondensingHxSeparator]] instead.
- This link **does not modify the mixture** of non-condensing gases passing through it.
- Unlike [[GunnsFluidHeatExchanger]], this link **does not model isentropic expansion** cooling.
- Heat transfer and condensation are **only modeled for forward flow** (Port 0 to Port 1).  Condensing heat exchangers are designed for one flow direction, so for reverse flow the gas passes through with no heat transfer or condensation.

## How To Use in GunnsDraw

The GunnsFluidCondensingHx can be connected in the same ways as [[GunnsFluidHeatExchanger]].

Each segment in the HX link typically has its own thermal aspect in a thermal network. Each fluid segment sends the convection heat flux to the thermal aspect (the "Q" sim bus data from the GunnsFluidHeatExchanger diagram), and receives a wall temperature from the thermal aspect (the "T" data).

**Port Connection Rules** (These are limitations on the port connection to nodes that the link enforces in run-time):

- Ports 0 and 1 cannot connect to the same non-Ground node.

**Other Rules** (These are extra rules you should always try to follow):

- Both nodes must be gas phase.
- Water vapor (GUNNS_H2O) must be a fluid constituent in the network.
- Same as [[GunnsFluidConductor]].
- Use as few segments as you can and still achieve the desired results. An excess number of segments uses more memory but gives no additional fidelity.
- For best results with condensing heat exchangers, use a separate thermal network just for the HX segment thermal aspects, configured in DUMMY mode (same recommendation as [[GunnsFluidHeatExchanger]]).

## Configuration Data Parameters

- **maxConductivity**: Same as [[GunnsFluidConductor]].

- **numSegments** (default = 0, must be > 0): This is the number of segments used in this heat exchanger link. More segments generally provide better accuracy for condensation modeling, but with diminishing returns.

- **htcCoeff0** (default = 0.0 W/K, must be >= 0): This is the 0th-order (constant) term in the heat transfer coefficient equation. This represents the base heat transfer coefficient when there is no flow.

- **htcCoeff1** (default = 0.0 W·s/K/kg, must be >= 0): This is the 1st-order coefficient in the heat transfer coefficient equation. This scales the contribution of mass flow rate to the overall heat transfer coefficient.

- **htcExponent** (default = 0.0, must be in range 0.05-20): This is the exponent applied to the mass flow rate in the heat transfer coefficient calculation.

- **htcLimit** (default = 0.0 W/K, must be >= FLT_EPSILON): This is the upper limit on the total heat transfer coefficient. This prevents unrealistic heat transfer rates at very high flow rates.

### Heat Transfer Coefficient

The total heat transfer coefficient is calculated as follows. The real-world value depends on flow regime and heat exchanger geometry.
<p><div align=center> HTC<sub>total</sub> = htcCoeff0 + htcCoeff1 * ṁ <sup>htcExponent</sup></p></div>
<br>

The mass flow rate used in this equation is limited to a maximum of 10 kg/s, and the total heat transfer coefficient is limited to the range (0 - **htcLimit**).

Unlike [[GunnsFluidHeatExchanger]], which uses a constant overall heat transfer coefficient, this link uses a flow-dependent calculation. The total coefficient is divided equally among all segments, and individual segments cannot have different coefficients in this link. The segment coefficient is a single value shared by all segments, and it is recalculated from the above equation every pass, so it can't be overridden per segment from the Trick input file either. This differs from [[GunnsFluidHeatExchanger]], which accepts optional per-segment coefficient overrides in its input data. If you need different coefficients per segment, use separate GunnsFluidCondensingHx links in series.

## Input Data Parameters

- **malfBlockageFlag**: Same as [[GunnsFluidConductor]]. This malfunction blocks the main air flow path through the HX. It does not affect the condensation calculations directly, but reduced flow will affect condensation rate.

- **malfBlockageValue**: Same as [[GunnsFluidConductor]].

- **wallTemperature** (default = 0.0 K, must be >= FLT_EPSILON): This is the initial wall temperature of all segments in the HX link. There is no capability to set different initial temperatures for each segment. However, the segment wall temperatures are almost always driven by their thermal aspects, and those thermal aspect temperatures can be initialized to different values.

## Malfunctions

- **mMalfHxDegradeFlag**, **mMalfHxDegradeValue** (--): The HX degrade malfunction.  When active, the heat transfer coefficient of each segment is multiplied by **mMalfHxDegradeValue** (limited to >= 0).  Values less than 1 degrade the heat transfer, and values greater than 1 increase it.  This can be set from the Trick input file or events, or with the link's `setMalfHxDegrade()` method.

## Common Problems

**Segment temperature out of range warning**: This message indicates that a HX segment has a wall temperature that is out of the valid range (273.15-572.999 K). Since the segment temperature usually comes from a thermal aspect, this is typically due to the coolant loop being too hot or too cold. Most often this occurs at the lower temperature range, as condensing heat exchangers try to get as close to the freezing point of water as possible without actually freezing. Check your thermal network tuning and heat balance.

**No condensation occurring**: If you expect condensation but none is happening, check:
- Is GUNNS_H2O present in the network fluid configuration?
- Is there water vapor in the gas stream (check partial pressure)?
- Are the HX wall temperatures below the dewpoint of the incoming air?
- Is there sufficient flow rate through the HX?
- Is the blockage malfunction active?
- Is the flow in the forward direction (Port 0 to Port 1)?  There is no condensation in reverse flow.
- Is the HX degrade malfunction active with a small value?

**Excessive condensation**: If condensation rates are unrealistically high:
- Check that wall temperatures are not unrealistically cold
- Verify the heat transfer coefficient is tuned correctly
- Consider if the number of segments is appropriate

## References

N/A