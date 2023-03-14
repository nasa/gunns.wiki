**This page is in work**

This page describes the generic bi-directional flow electrical interface provided with the GUNNS repository.  This is a generic C++ model to determine the electrical current direction across a bus between two separate power models.  This code has no dependencies on GUNNS, Trick, or any other libraries besides ANSI-standard C++.  It is intended for use in both GUNNS/Trick and non-GUNNS/Trick simulations and power models.

The code for this interface is in _gunns/aspects/electrical/PowerBus/GunnsElectDistributed2WayBus.hh_ and _.cpp_.

For use in GUNNS models, this interface is wrapped by the GUNNS link [[GunnsElectDistributedIf]].

![Distributed_Vehicle_Power_Example](https://user-images.githubusercontent.com/47796628/225097354-7bac9c1d-154c-4c09-bc26-2b5a07fa4cd2.png)

**TBD**