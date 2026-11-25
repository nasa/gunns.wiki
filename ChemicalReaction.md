# ChemicalReaction

## Background

The `ChemicalReaction` class provides a framework for modeling chemical reactions in GUNNS simulations. Unlike traditional GUNNS links, this is a utility class that defines the stoichiometry, thermodynamics, and kinetics of chemical reactions. These reaction definitions are used by GUNNS reactor links (such as `GunnsFluidReactor` and `GunnsFluidHotReactor`) to simulate chemical processes like CO2 scrubbing, trace contaminant removal, and fuel production.

Each chemical reaction is defined by:

- **Reactant and Reagent**: The two input compounds consumed by the reaction
- **Products**: One or two output compounds produced by the reaction
- **Mole Ratios**: The stoichiometric coefficients for each compound
- **Reactant Efficiency**: The fraction of available reactant that actually reacts (0-1)
- **Maximum Reactant Rate**: An upper limit on how fast the reactant can be consumed (kg/s)
- **Reaction Heat**: The enthalpy change of the reaction (kJ/mol), positive for exothermic, negative for endothermic
- **Reaction Heat Scale Factor**: A multiplier for the reaction heat

The `DefinedChemicalReactions` class provides a library of pre-configured reactions commonly used in life support and propulsion systems.

## Defined Chemical Reactions

The following reactions are available in the `DefinedChemicalReactions` class:

### CO_REMOVAL

**Carbon Monoxide Oxidation**

**Reaction:** 2CO + O₂ → 2CO₂

**Parameters:**
- Reactant Efficiency: 0.80
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: 0.0 kJ/mol (not modeled)

**Description:** Oxidizes carbon monoxide to carbon dioxide. Used in trace contaminant control systems to remove toxic CO from cabin air.

---

### CH4_REMOVAL

**Methane Oxidation**

**Reaction:** CH₄ + 2O₂ → CO₂ + 2H₂O

**Parameters:**
- Reactant Efficiency: 0.64
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: 0.0 kJ/mol (not modeled)

**Description:** Oxidizes methane to carbon dioxide and water. Used in trace contaminant control systems to remove CH₄ from cabin air.

---

### H2_REMOVAL

**Hydrogen Oxidation**

**Reaction:** 2H₂ + O₂ → 2H₂O

**Parameters:**
- Reactant Efficiency: 1.00
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: 0.0 kJ/mol (not modeled)

**Description:** Oxidizes hydrogen to water. Used in trace contaminant control systems to remove H₂ from cabin air.

---

### LIOHH2O_SYNTHESIS

**Lithium Hydroxide Monohydrate Formation**

**Reaction:** H₂O + LiOH → LiOH·H₂O

**Parameters:**
- Reactant Efficiency: 0.5
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: 60.668 kJ/mol (exothermic)
- Reaction Heat Scale Factor: 1.0

**Description:** Forms lithium hydroxide monohydrate from water and lithium hydroxide. This is the first step in a LiOH CO₂ scrubber system. The monohydrate is required before CO₂ can be absorbed.

**Note:** This reaction works in parallel with `LI2CO3_FORMATION` to model a realistic LiOH scrubber cannister with dependency on H₂O input and lag time before CO₂ absorption begins.

---

### LI2CO3_FORMATION

**Lithium Carbonate Formation**

**Reaction:** CO₂ + 2LiOH·H₂O → Li₂CO₃ + 3H₂O

**Parameters:**
- Reactant Efficiency: 1.0
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: -15.9 kJ/mol (endothermic)
- Reaction Heat Scale Factor: 1.0

**Description:** Absorbs carbon dioxide using lithium hydroxide monohydrate to form lithium carbonate and water. This is the primary CO₂ removal reaction in a LiOH scrubber system.

**Note:** This reaction works in parallel with `LIOHH2O_SYNTHESIS` to model a realistic LiOH scrubber cannister. Use lower efficiencies (< 0.5) in the reactor link to increase the lag between flow start and CO₂ absorption ramp-up.

---

### NH3_REMOVAL

**Ammonia Removal**

**Reaction:** 2NH₃ + H₃PO₄ → (NH₄)₂(HPO₄)

**Parameters:**
- Reactant Efficiency: 0.90
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: 0.0 kJ/mol (not modeled)

**Description:** Removes ammonia using phosphoric acid to form diammonium hydrogen phosphate. Used in trace contaminant control systems to remove NH₃ from cabin air.

---

### SABATIER_RXN

**Sabatier Reaction**

**Reaction:** CO₂ + 4H₂ → 2H₂O + CH₄

**Parameters:**
- Reactant Efficiency: 0.90
- Maximum Reactant Rate: 0.001 kg/s
- Reaction Heat: 165.0 kJ/mol (exothermic)
- Reaction Heat Scale Factor: 1.0

**Description:** Converts carbon dioxide and hydrogen into water and methane. Used in life support systems to recover oxygen from CO₂ (via subsequent water electrolysis) and in propulsion systems to produce methane fuel.

---

## How To Use In Your Model

The `ChemicalReaction` class is not used directly in GUNNS networks. Instead, it provides reaction definitions that are used by GUNNS reactor links such as:

- **GunnsFluidReactor**: Models a chemical reactor without temperature-dependent reaction rates
- **GunnsFluidHotReactor**: Models a chemical reactor with temperature-dependent reaction rates and heat generation/absorption

**Setting Up a Reactor:**

To configure a reactor link to use defined chemical reactions:

1. **Create a Reactions List** in GunnsDraw that specifies which reactions the reactor performs (e.g., `tccsReactions`)
2. **Create a Compounds List** in GunnsDraw that contains all compounds used by all reactions in your Reactions list (e.g., `tccsCompounds`)
3. **Configure the reactor link** with references to these lists in its configuration data
4. **Initialize compound masses** in the Compounds list for any non-fluid compounds (catalysts, etc.)

**Example for a LiOH CO₂ Scrubber:**

Configure a `GunnsFluidHotReactor` with two parallel reactions:
- `ChemicalReaction::LIOHH2O_SYNTHESIS`
- `ChemicalReaction::LI2CO3_FORMATION`

The Compounds list must include: H₂O, LiOH, LiOH·H₂O, CO₂, and Li₂CO₃

The first reaction forms the monohydrate from incoming water vapor, and the second reaction absorbs CO₂. This creates a realistic lag behavior where the scrubber must first become wetted before it can effectively remove CO₂.

**Example for a Sabatier Reactor:**

Configure a `GunnsFluidHotReactor` with:
- `ChemicalReaction::SABATIER_RXN`

The Compounds list must include: CO₂, H₂, H₂O, and CH₄

This will convert CO₂ and H₂ into H₂O and CH₄, with heat generation that must be removed by a cooling system.

**Example for Trace Contaminant Control:**

Configure a `GunnsFluidReactor` with multiple reactions:
- `ChemicalReaction::CO_REMOVAL`
- `ChemicalReaction::CH4_REMOVAL`
- `ChemicalReaction::H2_REMOVAL`
- `ChemicalReaction::NH3_REMOVAL`

The Compounds list must include all reactants, reagents, and products for these reactions.

## Reaction Parameters

### Reactant Efficiency

The reactant efficiency (0-1) represents the fraction of available reactant that actually undergoes the reaction. An efficiency of 1.0 means all available reactant (limited by stoichiometry and reagent availability) will react. Lower efficiencies model:

- Incomplete reactions due to kinetic limitations
- Mass transfer limitations in the reactor
- Catalyst degradation or poisoning
- Desired control of reaction rate for stability

The reactor link can override the default efficiency defined in the `ChemicalReaction` class.

### Maximum Reactant Rate

This parameter (kg/s) limits the maximum rate at which the reactant can be consumed, regardless of how much reactant is available. This models:

- Reactor size limitations
- Catalyst bed capacity
- Heat removal limitations
- Safety limits

### Reaction Heat

The reaction heat (kJ/mol) represents the enthalpy change of the reaction:

- **Positive values**: Exothermic reactions that release heat
- **Negative values**: Endothermic reactions that absorb heat
- **Zero**: Heat effects not modeled for this reaction

The heat is calculated based on the mole ratio of product 1 and scaled by the `mReactionHeatScaleFactor` to allow tuning of the thermal effects. Only `GunnsFluidHotReactor` models reaction heat; `GunnsFluidReactor` ignores it.

### Mole Ratios

The stoichiometric coefficients define the balanced chemical equation. For example, in the Sabatier reaction:
- Reactant (CO₂) mole ratio: 1.0
- Reagent (H₂) mole ratio: 4.0
- Product 1 (H₂O) mole ratio: 2.0
- Product 2 (CH₄) mole ratio: 1.0

These ratios are converted to mass ratios internally using the molecular weights of the compounds.

## Common Problems

**Reaction not proceeding**: If a reaction is not occurring as expected, check:
- Is the reactant present in the fluid stream?
- Is the reagent present in sufficient quantity (based on mole ratios)?
- Is the reactor link properly configured with the reaction type?
- Is the maximum reactant rate limiting the reaction?
- Are all required compounds present in the Compounds list?
- For fluid compounds, are they present as fluid constituents in the network?

**Initialization exception - compound not found**: This typically means:
- A compound used by a reaction is not in the Compounds list
- A compound that should be a GUNNS fluid is not present as a fluid constituent in the network

**Unexpected thermal behavior**: If heat generation/absorption is not as expected:
- Check that the reactor link is a `GunnsFluidHotReactor` (not `GunnsFluidReactor`)
- Verify the reaction heat value and scale factor
- Ensure the thermal network is properly connected to remove/supply heat

**LiOH scrubber not absorbing CO₂**: For the LiOH scrubber reactions:
- Ensure both `LIOHH2O_SYNTHESIS` and `LI2CO3_FORMATION` are configured
- Check that water vapor is present in the input stream
- The monohydrate must form first before CO₂ can be absorbed
- Lower efficiencies increase the lag time - this is intentional for realism
- Verify that LiOH is initialized with sufficient mass in the Compounds list

**Reactions occurring in wrong order**: Reactions are performed serially in the order they appear in the Reactions list. If a compound is involved in multiple reactions, the order may affect the results. Reorder the reactions in your Reactions list if needed.

## References

N/A