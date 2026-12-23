# tron

> **WARNING:** this version is Python 3 only in preparation for SDSS-V. For SDSS-IV, use the ``python2`` branch.

Central communications hub for operations software processes. Manages the flow of command and reply messages and authenticates users. The product itself is called "tron".

## Actor configuration

Each actor has a section under `actors` in the configuration file of the location (`tron/config/<location>.json`), with its `host` and `port`. The following option is also accepted; restart the nub (`hub startNubs <actor>`) after changing it.

- `sendCommanderCID` (default `false`): identify each command sent to the actor with the commander ID given by whoever issued it (e.g. `hal.hal`), instead of the name of its connection to the hub (e.g. `client.v3`). The connection name is still sent if the ID does not have the `program.user` form, as happens with the commands of the hub itself (`.hub`). Note that the commander ID is not verified by the hub. It only affects nubs that send the commander.

