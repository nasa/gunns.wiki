**NOTE -- this page is in work**

GUNNS includes code to help you automatically optimize, or tune, your models.  This code resides in the _gunns/core/optimization/_ folder.  An optimization scheme is selected from the set of schemes we have implemented.  So far we have implemented two schemes, described below, but we may implement more in the future.  The optimization uses [Trick Monte Carlo](https://nasa.github.io/trick/tutorial/ATutMonteCarlo) to run your model in batch runs, allowing the optimization scheme to improve the model tuning towards achieving a desired set of model outputs.

# Optimizers

[[Particle Swarm Optimization]]

[[Gradient Descent Optimization]]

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
