# GunnsDriveShaftSpotter

## Background
This GUNNS Spotter class implements a drive shaft, used to couple a [GunnsGasTurbine](GunnsGasTurbine) to a [GunnsGasFan](GunnsGasFan). Any number of turbines and fans can be attached to the shaft, which must be done during a call to the **addImpeller()** function.

```
simobj.network.fluid.driveShaft.addImpeller(simobj.network.fluid.compressor)
simobj.network.fluid.driveShaft.addImpeller(simobj.network.fluid.turbine)
```

The drive shaft model sums the external torques of all objects attached to it, then calculates its shaft speed. This speed is then imposed on all of the connected impellers (turbine and compressor/fan).

The spotter makes three power calculations, based on the enthalpy into and out of each turbomachine. These variables are simply outputs that can be delivered to an external model that calculates electricity generation, if needed.

`mPowerOutTurb` = &#951;<sub>turb</sub>ṁ(_h_<sub>turb,out</sub> - _h_<sub>turb,in</sub>)<br>
`mPowerInFan` = ṁ(_h_<sub>comp,in</sub> - _h_<sub>comp,out</sub>)<br>
`mPowerExcess` = `mPowerOutTurb`-`mPowerInFan`





