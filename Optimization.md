**NOTE -- this page is in work**

GUNNS includes code to help you automatically optimize, or tune, your models.  This code resides in the _gunns/core/optimization/_ folder.  An optimization scheme is selected from the set of schemes we have implemented.  So far we have implemented two schemes, described below, but we may implement more in the future.  The optimization uses [Trick Monte Carlo](https://nasa.github.io/trick/tutorial/ATutMonteCarlo) to run your model in batch runs, allowing the optimization scheme to improve the model tuning towards achieving a desired set of model outputs.

# Optimizers

## Particle Swarm Optimization (PSO)

[PSO](https://en.wikipedia.org/wiki/Particle_swarm_optimization) is a good method for multi-variate optimization, meaning it's good for tuning multiple parameters of your model simultanously.  This is implemented with _gunns/core/optimization/GunnsOptimParticleSwarm_.

Our PSO is demonstrated in the _gunns/sims/SIM_mc_ sim with the _RUN_mc/input.py_ input file.  We have a simple fluid network defined in the _gunns/sims/SIM_mc/model/GunnsMcModelFluid.xml_ drawing, shown below for reference.  We annotated the 4 'truth' tuning targets (in red) we are optimizing, and the 4 model parameters (in blue) for which we have a trend of data that we are trying to achieve.

![GunnsMcModelFluid](https://github.com/nasa/gunns/assets/47796628/e1a9b832-2467-45c1-9970-e3c396854376)

The _RUN_mc/input.py_ file shows how we configure the PSO.  The swarm has 30 particles and runs 100 iterations, for 3000 model runs total.  The target trajectories of the 4 blue parameters is given in the _input_driver_data.csv_ file.  The PSO searches the state space (the 4 red parameters) for the best set of values that causes the model to produce the same target trajectories.  We define the state space as the range of tuning values for conductivity of the 2 valves and 2 conductors we are trying to optimize, giving them a range from zero to 10 times the actual truth tuning - we choose 10x because tuning GUNNS fluid conductors with the real hydraulic cross-sectional area is usually within 1 order of magnitude of the tuned value needed for accurate performance.

The PSO converges to within 1% error for all 4 parameters after 100 iterations, shown below:

![tuning_error](https://github.com/nasa/gunns/assets/47796628/3353ca00-9cd8-4858-ac27-e08ca0224aed)

The cost function improves towards zero over the 100 iterations.  We show the best cost of the swarm, and the costs of 2 individual particles for comparison:

![cost_history](https://github.com/nasa/gunns/assets/47796628/c47c9f6a-07e2-43e6-b2db-328090166bc1)

This shows the tuning improving towards the 'truth' values.  We plot the state as the sum of the 2 valve conductances for the X axis and the sum of the 2 conductors as the Y axis:

![swarm_state_history](https://github.com/nasa/gunns/assets/47796628/b18c8ea9-5013-4fbf-81c4-072eab5a9767)

## Gradient Descent (GD)

[GD](https://en.wikipedia.org/wiki/Gradient_descent) is a good method for improving a single parameter, once your estimate is close to the truth.  Although our implementation supports multi-variate tuning, in practice we find it doesn't perform reliably for more than one variable, so we recommend just using this to tune a single variable.  Also, GD only converges to the minimum within the local trough that you start in, so it isn't good at finding the global minimum unless you start it in the same trough as the global minimum.

TBD in work...

# How to Use

TBD in work...

# Examples

TBD in work...

# MC/PSO Prototype

_This is old information describing the prototype in the v19.4 release, included for reference until I finish the write-up above._

New in release v19.4, we have added a prototype capability to automatically tune a model using a Particle Swarm Optimization scheme and Trick's Monte Carlo capability.  As of now, it is working well enough to demonstrate automatic tuning of fluid conductors in a simple fluid network.  Note that this is still very new and incomplete, and will undergo many changes going forward, so use this at your own risk for now.

Although we started this effort in order to help users tune GUNNS fluid networks in particular, this implementation is generic and not specific to GUNNS models.  It could conceivably be used to optimize any model in a Trick sim.

We currently have this prototype in _gunns/sims/SIM_mc_, but note that this will eventually move and get replaced.  The monte carlo manager and PSO scheme are implemented in _gunns/sims/SIM_mc/model/GunnsMonteCarlo_, and the test fluid model is in _model/GunnsMcModelFluid_.  Eventually, the PSO scheme will get moved out, and the MC manager will have a generic interface to the optimizer scheme as a plug-in, so we can easily swap out different optimizers.  We may implement other optimizers in the future, such as an adaptive genetic algorithm, amoeba, neural network, etc.

Before building the sim, you will need to use the _gunns/draw/netexport.py_ script to export the _GunnsMcModelFluid_ drawing to source code.  Then build the sim with trick-CP as usual.  Run the sim from the _SIM_mc/_ folder with _$ python3 ./pso.py_.  The _pso.py_ is a Python wrapper that invokes each iteration of the PSO swarm as a separate Trick MC sim run.  This is needed because, as of now, Trick does not give us enough control to sequence the MC slave runs in batches, which is what most parallelized optimization schemes need.

The input file defines:

* the input variables - these are the terms that are being optimized, such as fluid conductances.
* the output variables - these are the target output values that are trying to be reached, such as flow rates & pressures.  These can either be scalars, such as for optimizing a steady-state, or lists of values over time for matching a desired state trajectory.
* the driver variables - these are inputs to drive the model, such as valve positions over time.
* the PSO swarm configuration, such as number of particles, iterations, and weights.

Trajectory data for the input drivers and target output values are read from _input_driver_data.csv_ and _output_target_data.csv_, respectively.  The input file reads these files and loads their data into the MC manager during sim init.
 
The MC manager (_GunnsMonteCarlo_ object) must be added to the sim, and it has functions that run both before and after the model as Trick scheduled job calls.  This is all set up in _SIM_mc/S_define_.

The sim outputs the PSO swarm state and cost to the _pso_state.csv_ and _pso_cost_history.csv_ files - this is where you see the results.  The   optimized input variables are seen in the 'best_pos' columns in _pso_state.csv_, while the _pso_cost_history.csv_ shows the best cost function result from the swarm after each iteration.

# Forward Work

* Refactor _GunnsMonteCarlo_ to split the MC manager and PSO scheme into separate files, and implement a generic interface between the manager and optimizer
* Implement other optimizer schemes as needed, using the generic interface to the manager
* Figure out where to put this stuff -- maybe a new _gunns/core/optimization/_ folder
* Code cleanup & unit test
* Better demonstration sims
* Finish this wiki as a user's guide
* ...
