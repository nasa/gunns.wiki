**NOTE this page is in work...**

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
