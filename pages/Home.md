# General-Use Nodal Network Solver (GUNNS)

_**NOTE**_ *this Wiki has been migrated between platforms several times, and recently migrated here from a NASA-specific environment.  A lot of page links and text formatting are broken, and much of the content refers to the NASA-specific environment.  We'll try to fix broken things and re-write in more general language as we have time.*

## Overview

* [[Introduction]]
* [[Use_Cases]]
* [[Glossary]]
* [[FAQ]]
* [[Release_Notes]]
* [[GunnsDraw Wiki|GunnsDraw_Wiki_Start]] our model drawing tool using draw.io
* [[GunnShow Wiki|GunnShow_Wiki_Start]] our old & obsolete drawing tool, included for reference for legacy users
* [[Documents]]
* [[NASA Technology Disclosure|Tech_Disclosure]]
* [[NASA Standards Compliance]]
* [[Contact Info|Contact_Info]]

## User's Guide

_This is for the 'GunnSlingers' who just want to use the existing GUNNS tools to build models and integrate them in a simulation._

* Setup:
  * [[Getting Started|Getting_Started]]
  * [[Dependencies]]
  * [[Environment Setup|Environment_Setup]] - Setting up a native Linux environment...
  * [[Docker Environments|Docker-Environments]] - ...or you can just use Docker
* [[Training_Courses]]
* [[Link help pages|Link_Help_Pages]]
* [[Sim Bus User's Guide for GUNNS|Sim_Bus_Users_Guide_for_GUNNS]]
* [[Product files in the Trick simulation environment|Trick_Sim_Products]]
* [[Example Space Vehicle Sim]]
* [[Understanding the Aspect Architecture|Aspect_Architecture]]
* [[General_Hints_and_Advice]]
* [[Units]]
* [[Fluid Aspect|Fluid_Aspect]]
* [[Electrical Aspect|Electrical_Aspect]]
* [[Thermal Aspect|Thermal_Aspect]]
* [[Dynamics Aspect|Dynamics_Aspect]]
* [[Optimization]] - automatic network tuning with optimization schemes and Trick Monte Carlo
* [[Runtime Performance]] - CPU performance benchmarks
* GUNNS & [[ROSES]] - GPU-based solver options for speed
* GitHub Workflow (TBD)
* [[Links & References|User's_Guide_Links_References]]

## Developer Guide

_This is for 'GunnSmiths' or those who need to develop or extend GUNNS code.  Most often you'll need to modify or extend an existing GUNNS link class or write your own new class or spotter -- then this guide is for you._

* [[Open source submission guidelines|Open-Source-Submission-Guidelines]]
* [[File structure of the GUNNS repositories|File_Structure]]
* [[Coding & Design Standards|Coding-and-Design-Standards]]
* [[Run-Time Architecture & Class Diagrams|Run-Time_Architecture]]
* [[Coding for Trick Checkpoint/Restart|Trick Checkpoint/Restart]]
* Run-Time Sequence & Sequence Diagrams (TBD)
* Using Links vs. Spotters (TBD)
* The Link Interface (TBD)
* The Spotter Interface (TBD)
* [[The Solver|Solver]]
* [[Algebraic Solutions for 2-Node Cases|Algebraic_Solutions_for_2-Node_Cases]]
* [[Fluid Aspect design specifics|Fluid_Aspect_Design]]
* Electrical Aspect design specifics (TBD)
* Thermal Aspect design specifics (TBD)
* [[Running Outside of the Trick Environment|Running_Without_Trick]]
* [[Continuous Integration|Continuous Integration]]
* [[Unit Testing|Unit_Testing]]
* [[Validation Plan|Validation_Plan]]
