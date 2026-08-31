## Background
This GUNNS Spotter class implements a drive shaft, used to couple a [GunnsGasTurbine](../GunnsGasTurbine) to a [GunnsGasFan](../GunnsGasFan). Any number of turbines and fans can be attached to the shaft, which must be done during a call to the **addImpeller()** function.

```
simobj.network.fluid.driveShaft.addImpeller(simobj.network.fluid.compressor)
simobj.network.fluid.driveShaft.addImpeller(simobj.network.fluid.turbine)
```

The drive shaft model sums the external torques of all objects attached to it, then calculates its shaft speed. This speed is then imposed on all of the connected impellers (turbine and compressor/fan).

The spotter makes three power calculations, based on the enthalpy into and out of each turbomachine. These variables are simply outputs that can be delivered to an external model that calculates electricity generation, if needed.

`mPowerOutTurb` = &#951;<sub>turb</sub>ṁ(_h_<sub>turb,out</sub> - _h_<sub>turb,in</sub>)<br>
`mPowerInFan` = ṁ(_h_<sub>comp,in</sub> - _h_<sub>comp,out</sub>)<br>
`mPowerExcess` = `mPowerOutTurb`-`mPowerInFan`

## How To Use in GunnsDraw
You'll find this spotter in the gunns/draw/libraries/GUNNS_Spotters.xml shape library. Because it is a spotter, the **GunnsDriveShaftSpotter** doesn't have port connections to nodes or links in the drawing. The associated gas and fan models must be added to the drive shaft with an external call to **addImpeller()**.

<img width="467" height="215" alt="Screenshot 2026-08-31 at 4 13 28 PM" src="https://github.com/user-attachments/assets/41c89bba-8642-4acf-bed5-668446c55dfa" />

### Class:

Path to the link object located here: [aspects/fluid/conductor/GunnsDriveShaftSpotter](../blob/master/aspects/fluid/conductor/GunnsDriveShaftSpotter.hh)

### ConstructorArgs:

This spotter needs no ConstructorArgs.

### Configuration Data Parameters:

* frictionConstant
* frictionMinSpeed
* inertia

### Input Data Parameters:

* motorSpeed

## Common Problems:

* The coupling of the compressor's and turbine's spin speeds makes the fluid network dangerously unstable. Before imposing a shared drive shaft to the network's compressor(s) and turbine(s), it is recommended to estimate the steady state impeller speed manually.

## References:

N/A
