**This page is in work**

This describes how we make GUNNS compatible with Trick's checkpoint/restart capability.

Quick summary points:

* The checkpointed-ness of a variable is controlled with the _trick_chkpnt_io()_ field in the Trick comment in the variable declaration.  For example:

```
double mVelocity; /**< (m/s) trick_chpnt_io(**) This is not checkpointed by overriding the I/O setting. */
```

* The _trick_chkpnt_io()_ field is optional, and should be put after the units field and before the comment field, when used.
* If the _trick_chkpnt_io()_, is not specified, then the checkpointed-ness of a variable matches the Trick IO field.  For example:

```
double mVelocity; /**< (**) (m/s) This is not checkpointed because of the I/O setting. */
```

* The _trick_chkpnt_io()_ field overrides the Trick IO field for determining checkpointed-ness.  For example:

```
double mVelocity; /**< (**) (m/s) trick_chpnt_io() This is checkpointed by overriding the I/O setting. */
```

* On a pointer to a dynamic allocation, the _trick_chkpnt_io()_ field only controls the checkpointed-ness of the pointer itself (the address value), not the actual dynamic memory.
  * If Trick knows about the dynamic memory (allocated with the TMM instead of new/delete, etc.) then Trick always checkpoint/restarts the dynamic array, and there's no way to control it.
  * Only way to not checkpoint-restart a dynamic array is to hide it from Trick, i.e. use new/delete instead of TMM
    * But then it's not visible on TV, so this is a trade-off.
  * In general, there is usually no good reason to checkpoint a pointer, so we usually _trick_chkpnt_io(**)_ them.

* Because the Trick IO field defaults to I/O enabled, and checkpointed-ness defaults to match the Trick I/O field, then **by default, Trick checkpoints everything**.
  * This is actually bad - it adds unneeded bloat to the checkpoint files, and more things that can break in the restart.

* **What to checkpoint?**
  * Inputs to your model
  * Persistent state - terms that need to persist from one pass to the next
    * This generally includes any output of a numerical integration, when the output is an input to next pass integral
    * Counters: (elapsedTime += dt; FrameCounter++) are also numerical integrations

* Sim Bus is NOT checkpointed
  * Therefore you should checkpoint your inputs intended from Sim Bus

* Goal of checkpoint/restart is _**repeatability**_:
  * TBD show the A-C-B-C trajectory chart





