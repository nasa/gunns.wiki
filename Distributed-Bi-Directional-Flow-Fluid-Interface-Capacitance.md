**TODO this page is in work**

# What is Capacitance

This article describes the fluid capacitance used by the _GunnsFluidDistributed2WayBus_ and how to calculate it for your local model.

In general, the fluid capacitance, _C_, at a location is the amount of fluid moles, _n_, added to the location to raise its pressure, _p_,  by unit.  We can write this as _C = dn/dp_, and we use the base SI units of (mol/Pa).

What we're after for this interface is more akin to what GUNNS calls 'network capacitance'.  This considers that the model likely has more than one location (more than one volume), and when you add that mole of fluid to one location, some of that fluid spreads out to the rest of the model, thus affecting your _C_.

The interface needs to know specifically what the _dn/dp_ is _**over one timestep**_.  In other words, if you add a mole of fluid to your model, and allow it to spread throughout the rest of your model over one timestep, what is the resulting change in pressure over that timestep?  This depends on how fast the fluid spreads throughout your model.  If you model the various valves, hatches & pipes in your systems as perfect conductors that don't restrict flow through them at all, then the fluid spreads out instantly and you don't have to consider the timestep.  However if you model those components realistically such that they flow a finite amount of fluid as some function of the delta-pressure across them, then it takes time for your model to return to steady-state after adding that one mole of fluid, likely more time than a single timestep.

So, the best way to calculate your capacitance is to perform a mock solution of your model - do a 'what-if' update of your model on the side.  Take your initial model pressure, _p<sub>0</sub>_.  Add a mole of fluid to your model, and solve the model for a new mock pressure _p<sub>mock</sub>_ after one time step.  Then compute the capacitance as:

C = dn/dp = 1/(p<sub>mock</sub> - p<sub>0</sub>)

Then throw away that mock solution and return your model to its real _p<sub>0</sub>_ state.

[[More about GUNNS network capacitance here|Network_Capacitance]].  This is GUNNS-specific and doesn't apply exactly to a non-GUNNS model, but helps explain the concept.

[[More about fluid capacitance and how it relates to volume and compressibility here.|Fluid_Capacitance]]

[[More about the electrical-fluid-thermal analog for capacitance, and how it is implemented in GUNNS here.|Capacitance]]

### Interactions with other Interfaces

**TODO** also don't apply capacitance from Supplies...

### Equations for capacitance in a volume

If your model only has one homogenous volume in it, then you can calculate the capacitance directly.

For ideal gasses at constant volume _V_ and temperature _T_, the capacitance derives straight from the ideal gas law:

pV = nRT

n = pV/RT

C = dn/dp = d(pV/RT)/dp

**C = V/RT,** with _R_ being the universal gas constant.

For ideal gas in a non-constant volume as a function of pressure _V = f(p)_, such as an inflatable:

**C = (f + f'p) / RT**

For non-ideal fluids in a constant volume, where you can describe the compressibility as change in density, _&rho;_, over change in pressure: _d&rho;/dp_, capacitance is:

**C = (V/MW) * d&rho;/dp**, with _MW_ being the fluid molecular weight to convert from mass density &rho; to moles.

For non-ideal fluids in the above inflatable volume:

**C = (f * d&rho;/dp + &rho;f') / MW**
