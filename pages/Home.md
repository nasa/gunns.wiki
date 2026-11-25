<p align="center">
  <img src="images/come_and_git_it.PNG" alt="Come and Git It" width="300">
</p>

# General-Use Nodal Network Solver (GUNNS)

GUNNS is an open-source, reusable modeling framework that combines nodal circuit analysis with hydraulic, thermal, and electrical analogies to model flow networks. It is commonly used to model fluid, electrical, and thermal systems in time-domain simulations such as NASA's [Trick](https://github.com/nasa/Trick), for engineering analysis, mission planning, testing, and training. Models are drawn in [[GunnsDraw|GunnsDraw_Wiki_Start]], our draw.io-based design tool, which generates the run-time network code.

> **Note:** this Wiki has been migrated between platforms several times. Some page links and formatting are still broken, and some content refers to a NASA-specific environment. See the [[Wiki Rehost Notes|Wiki_Rehost_Notes]].

## Start Here

* [[Introduction]] - what GUNNS is and what it can do
* [[When Should I Use GUNNS?|Use_Cases]]
* [[Getting Started|Getting_Started]] - [[Dependencies]], [[native Linux setup|Environment_Setup]], or [[Docker|Docker-Environments]]
* [[Training Courses|Training_Courses]] - the Intro, Fluid Aspect and Electrical Aspect courses
* [[Glossary]] and [[FAQ]]

## Building Models

_For 'GunnSlingers' who use the existing GUNNS tools to build models and integrate them in a simulation._

* [[GunnsDraw|GunnsDraw_Wiki_Start]] - drawing networks and exporting them to code
* [[Link & Spotter Help Pages|Link_Help_Pages]] - how to configure and connect each GUNNS object
* [[Understanding the Aspect Architecture|Aspect_Architecture]]
* Aspects: [[Fluid|Fluid_Aspect]], [[Electrical|Electrical_Aspect]], [[Thermal|Thermal_Aspect]], [[Dynamics|Dynamics_Aspect]]
* [[Example Space Vehicle Sim|Example-Space-Vehicle-Sim]]
* [[Sim Bus User's Guide for GUNNS|Sim_Bus_Users_Guide_for_GUNNS]]
* [[Product Files in the Trick Simulation Environment|Trick_Sim_Products]]
* [[General Hints and Advice|General_Hints_and_Advice]]
* [[Units]]
* Performance: [[Optimization]] (automatic network tuning), [[Runtime Performance|Runtime-Performance]] (CPU benchmarks), and [[ROSES]] (GPU solver options)

## Developing GUNNS

_For 'GunnSmiths' who modify or extend GUNNS, such as writing a new link or spotter class._

* [[Open Source Submission Guidelines|Open-Source-Submission-Guidelines]]
* [[File Structure of the GUNNS Repositories|File_Structure]]
* [[Coding & Design Standards|Coding-and-Design-Standards]]
* [[Run-Time Architecture & Class Diagrams|Run-Time_Architecture]]
* [[The Solver|Solver]]
* [[Coding for Trick Checkpoint/Restart|Trick-Checkpoint-Restart]]
* [[Running Outside of the Trick Environment|Running_Without_Trick]]
* [[Unit Testing|Unit_Testing]] and [[Continuous Integration|Continuous-Integration]]

## Project Information

* [[Release Notes|Release_Notes]]
* [[Documents]] - presentations, papers and other reference documents
* [[Validation Plan|Validation_Plan]]
* [[NASA Standards Compliance|NASA-Standards-Compliance]]
* [[NASA Technology Disclosure|Tech_Disclosure]]
* [[Contact Info|Contact_Info]]
