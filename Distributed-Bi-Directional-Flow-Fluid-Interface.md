**NOTE this page is in work**

### Table of Contents

# Introduction

This page describes the generic bi-directional flow fluid interface provided with the GUNNS repository.  This is a generic C++ model to integrate two separate fluid models at an interfacing volume.  This code has no dependencies on GUNNS, Trick, or any other libraries besides ANSI-standard C++.  It is intended for use in both GUNNS/Trick and non-GUNNS/Trick simulations and power models.

The code for this interface is in _gunns/core/GunnsFluidDistributed2WayBus.hh_, _.cpp_, and its base class is in _gunns/core/GunnsDistributed2WayBusBase.hh, .cpp_. For use in GUNNS models, this interface is wrapped by the GUNNS link [[GunnsFluidDistributedIf]], which takes care of most of the additional considerations, such as Capacitance and applying the boundary conditions, automatically.  Refer to its link help page: [[GunnsFluidDistributedIf]] for use in GUNNS models.  But this Wiki article is mainly intended for the non-GUNNS users.  Non-GUNNS models should wrap the _GunnsFluidDistributed2WayBus_ code in a custom code layer that integrates it into their model and simulation environment.  Then there are additional considerations for operating it, detailed in this article.

For each fluid connection between distributed models, a _GunnsFluidDistributed2WayBus_ is instantiated in each model, on its side of the interface.  The _GunnsFluidDistributed2WayBus_ is designed to integrate with another instance of itself, its counterpart in the other model.  They communicate with data objects that are transported between them by the distributed simulation data network such as [High Level Architecture](https://en.wikipedia.org/wiki/High_Level_Architecture) or [Functional Mock-up Interface](https://en.wikipedia.org/wiki/Functional_Mock-up_Interface).  The paired _GunnsFluidDistributed2WayBus_ negotiate and handshake which side owns the state of the interface volume (the _Supply_ role), while the other side (the _Demand_ role) computes flow between its model and the interface volume.  This allows fluid to flow between the models through the interface in either direction, from the high-pressure side to the low-pressure side.  More on the Supply & Demand roles below.

### Distributed Models Example

Below we illustrate an example fluid model for the combined 'ISS' and 'VV' vehicles.  The two vehicles are docked, creating 2 interface volumes between them - the main 'vestibule', between their hatches, through which the astronauts can pass, and the 'IMV duct', a ventilation duct to help air circulation between them.  The IMV duct has an inline fan on the ISS side, and the ISS side also has an inline Atmosphere Revitalization System (ARS) that purifies the air.  The fan pushes air towards the VV side, creating an air circulation loop through the IMV ducts, open valves and hatches in the clockwise direction, as shown:

![Distributed_Fluid_Combined_Model](https://github.com/nasa/gunns/assets/47796628/74014ffe-1a50-46c8-9559-e7d4c5aae280)

Now we break these up into separate simulations and models for the respective vehicles, with our _GunnsFluidDistributed2WayBus_ to interface them, shown as the blue <-> symbols.  The red dashed lines represent the HLA data messages transferred between the _GunnsFluidDistributed2WayBus_ pairs.  Each interfacing volume (vestibule and IMV duct) is represented in both simulations, and how they are represented in each simulation is controlled by the _GunnsFluidDistributed2WayBus_ attached to them.

![Distributed_Fluid_Separate_Models](https://github.com/nasa/gunns/assets/47796628/94e89ec3-c3f4-4983-8ea2-e137a3a413a4)

### Quick Summary of Use

This illustrates the basic flow of data and operations for each step of the models.  Here we are just showing the vestibule interface, and omitting the IMV duct interface for clarity, but the concept is the same for each interfacing pair of _GunnsFluidDistributed2Waybus_:

![Distributed_Fluid_Data_Loop](https://github.com/nasa/gunns/assets/47796628/6ad23e3b-1d5d-4f43-8146-fdbfc9a050fd)

This summarizes the operations in the interface between the local model and the _GunnsFluidDistributed2Waybus_.  Taken from the _GunnsFluidDistributed2Waybus.hh_ comments: The order of operations between the local model and this object during each model step should be:
1.  this->mInData updated with incoming data from the interface data network.
2.  Model calls this->processInputs()
3.  Model calls this->isInDemandRole(), responds to role swap as needed.
4.  Model calls this->getFluidState() or getFlowState() based on role.
5.  Model applies the returned fluid or flow state boundary conditions to its interface volume.
6.  If in Demand role, model calls this->computeDemandLimit()
7.  Model does its main update.  If in Demand role, applies the demand flow rate limit.
8.  Model calculates its local capacitance at the interface.
9.  Model calls this->setFluidState() or setFlowState() based on role.
10. Model calls this->processOutputs()
11. Model calls this->isInDemandRole(), responds to role swap as needed.
12. Model calls this->popNotification() recursively until no notifications left, transfers notification to the sim's messaging system as desired.
13. this->mOutData transmitted across the interface data network to the other side.

TODO: 
* notes on Supply & Demand roles
* notes on stability and why we do it this way
* link to detailed how to compute Capacitance page

