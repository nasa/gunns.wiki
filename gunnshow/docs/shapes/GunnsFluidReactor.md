<!DOCTYPE html>
<html>
<body>

<h1>GunnsFluidReactor</h1>
<img src="gunnshow/docs/shapes/GunnsFluidReactor.png" alt="default_img">

<h3><u>Background</u></h3>
<p>This link extends [[GunnsFluidConductor]] with a model of
chemical reactions, including their reactants, products, and heat balance.  This link is similar
to the [[GunnsFluidAdsorber]] in that it reacts on the fluid
flowing through the conductive part of the link. The reactor can be configured to perform 1 or more
reactions, which happen in series -- the results
of each reaction feed into the input of the next reaction, etc.  This can limit the amount of reactants
available to following reactions, which is perhaps not ideal and is a model limitation.</p>
<p>GUNNS has a defined set of reaction types that can be used.  These are defined in the <i>Type</i> enumeration
in the [[ChemicalReaction]] class in the [ChemicalReaction.hh](https://github.com/nasa/gunns/blob/master/ms-utils/properties/ChemicalReaction.hh) file.  Some are
listed below, but see that file for the complete list of available reactions:
        <ul>
        <li>CO_REMOVAL (2CO + O2 --> 2CO2)</li>
        <li>CH4_REMOVAL (CH4 + 2O2 --> CO2 + 2H2O)</li>
        <li>H2_REMOVAL (2H2 + O2 --> 2H2O)</li>
        </ul>
<p>These reactions make use of a defined set of chemical compounds, which are defined in the <i>Type</i> enumeration
in the <i>ChemicalCompound</i> class in the 
[ChemicalCompound.hh](https://github.com/nasa/gunns/blob/master/ms-utils/properties/ChemicalCompound.hh) file.  Some are listed below, but see that file for the
complete list of available compounds:
        <ul>
        <li>NH42HPO4   (Di-Ammonium hydrogen phosphate)</li>
        <li>H3PO4      (Phosphoric Acid)</li>
        <li>NH3        (Ammonia)</li>
        <li>CH4        (Methane)</li>
        <li>H2         (Hydrogen)</li>
        <li>O2         (Oxygen)</li>
        <li>H2O        (Water)</li>
        <li>CO         (Carbon monoxide)</li>
        <li>CO2        (Carbon dioxide)</li>
        </ul>
        </p>
<p>Note that not all of these compounds are available as GUNNS fluids.  For those compounds that are
not GUNNS fluids (the list of fluids is defined in ms-utils/properties/FluidProperties class), the
reactor link treats them as either stored
catalysts (reactants) or captured products that remain trapped within the link as solids, etc. As
reactants, these compounds can feed the reaction until they run out, similar to the adsorbed mass
in an adsorber link. Compounds that are fluid constituents are always passed
through from inlet to outlet and either removed from the network (reactants) or added to the downstream
node as products.</p>
<p>These reactions are not temperature-dependent.  For temperature-dependent reaction rates, use a
[[GunnsFluidHotReactor]].  The reaction rate in this link is
always 100% efficient, meaning it always uses the available reactants in the incoming mass flow up
until one of the reactants is used up.  All reactions also have a maximum reaction mass rate that is
imposed here - this is a property of the ChemicalRections class.  </p>
<p>Like most fluid conductors, this link models the isentropic expansion and heat convection effects
on the fluid exit temperature.</p>


<h3><u>How To Use in GunnsDraw</u></h3>
<p>This link can be connected to nodes in the same ways as a
[[GunnsFluidConductor]]. 
Similar to [[GunnsFluidJumper]], reactors involve several steps
to set up properly.  The reactor link requires a list of reactions and compounds to model.
These lists are defined by a <i>Reactor Reactions</i> and a <i>Reactor Compounds</i> list in GunnsDraw, respectively.
Default shapes for these lists are found in the GUNNS_Fluid.xml shape library, circled below:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidReactorStep1.png" alt="default_img"></div>
<p>Drag one of each into your network container.  They can be expanded by clicking the '+' symbol in the
left side of their title bar.  Expanding a default set of lists will look like this:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidReactorStep2.png" alt="default_img"></div>
<p>Now, give each list a unique name in the network by editing their titles in their title bars.
In the Reactions list, modify the list data items to list the reactions types, from [[ChemicalReaction]] above,
that the reactor link is to model.  New rows can be inserted by selecting a row, then clicking &lt;Ctrl+Enter&gt;,
and rows can be deleted by selecting a row and clicking &lt;Delete&gt; or &lt;Backspace&gt;.  The reactor link
will model the reactions as occurring in the order they are listed in this list.  Similarly, modify the Compounds list
to contain the entire set of compounds, from <i>ChemicalCompound.hh</i> above, used by all the reaction types
in your Reactions list.  Make sure that each reaction you use has every one of the compounds it needs listed in
your Compounds list.  The compounds that each reaction type needs is in [[ChemicalReaction]].  The compounds can
be in any order in the list, but don't duplicate compounds or reactions in a list.
Specify any initial mass of a particular compound present in the reactor in the <i>Mass</i> column.
This would be important for catalysts in a reaction for which we don't have a fluid type, like H3PO4 in the
example shown below.  This is an example of what these two lists would look like for a set of reactions:</p>
<div align=center><img src="gunnshow/docs/shapes/GunnsFluidReactorStep3.png" alt="default_img"></div>
<p>Multiple reactor links can use the same lists, and a network can have multiple lists.  For example, 
you could have multiple Compounds lists for the same Reaction list, specifying different initial compound masses.
You could have multiple sets of Reactions and Compounds lists for different types of reactors.</p>
</p>Now you are ready to give the Reaction & Compounds lists to the reactor link's configuration
data, as described below.</p>

<p><b>Port Connection Rules</b> (These are limitations on the port connection to nodes that the link enforces in run-time)<b>:</b></p>
        <ul>
        <li>Same as [[GunnsFluidConductor]].</li>
        </ul>

<p><b>Other Rules</b> (These are extra rules you should always try to follow)<b>:</b></p>
        <ul>
        <li>Do not mix fluid phases across the link.  That is, both nodes should contain the same phase (gas or liquid), and not different phases.</li>
        </ul>
        
<p><b>Configuration Data Parameters:</b></p>
        <ul>
        <li><b>maxConductivity</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>expansionScaleFactor</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>reactions</b> (default = NULL, must not be NULL): Always use: <i>&netReactions</i></li>
        <li><b>reactionTypes</b> (default = NULL, must not be NULL): This is the name of a
        Chemical Reactions list you created that specifies which reactions this reactor performs, i.e.
        <i>tccsReactions</i></li>
        <li><b>nReactions</b> (default = 0, must be > 0): This is the number of reactions in the given
        <b>reactionTypes</b>.</li>
        <li><b>compounds</b> (default = NULL, must not be NULL): Always use: <i>&netCompounds</i></li>
        <li><b>compoundTypes</b> (default = NULL, must not be NULL): This is the name of a
        Chemical Compounds list you created that contains all of the compounds that all of the reactions
        in the given <b>reactionsTypes</b> uses, i.e. <i>tccsCompounds</i>.  Also
        note that all compounds that are GUNNS fluid constituents must be present in the network.</li>
        <li><b>nCompounds</b> (default = 0, must be > 0): This is the number of compounds in the given
        <b>compoundTypes</b>.</li>
        <li><b>thermalLength</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>thermalDiameter</b>: Same as [[GunnsFluidValve]].</li>
        <li><b>surfaceRoughness</b>: Same as [[GunnsFluidValve]].</li>
        </ul>
        
<p><b>Input Data Parameters:</b></p>
        <ul>
        <li><b>malfBlockageFlag</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>malfBlockageValue</b>: Same as [[GunnsFluidConductor]].</li>
        <li><b>totalMasses</b> (default = NULL, must not be NULL): Always use: "<b>compoundTypes</b>Masses.array"
        (not including quotes), i.e. <i>tccsCompoundsMasses.array</i></li>
        <li><b>wallTemperature</b>: Same as [[GunnsFluidValve]].</li>
        </ul>


<h3><u>Common Problems</u></h3>
<p>
        <ul>
        <li><b>Initialization Exceptions:</b> Typical problems with set-up involve missing compounds.
        Either a compound that a reaction expects is not in the compounds list, or a compound that is
        a GUNNS fluid is not present as a fluid constituent in the network.</li>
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
