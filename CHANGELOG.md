# Changelog

This document records the main changes to the tron code.

## Next release

### 🚀 New

* [#2](https://github.com/sdss/tron/pull/2): Add a `sendCommanderCID` actor configuration option to send actors the commander ID of each command (e.g. `hal.hal`) instead of the name of the commander's connection (e.g. `client.v3`). Off by default.

### 🔧 Fixed

* [#2](https://github.com/sdss/tron/pull/2): Fail the unfinished commands of an actor when it disconnects or its nub is stopped or restarted, instead of leaving the commanders waiting forever.

## 5.0.0 - January 7, 2022

### 🚀 New

* Refactored to work with Python 3 (only).
* Implemented proper packaging.
* Allow to set logs directory as `$TRON_LOG_DIR`.
* Automatic reloading of nubs on `hub startNubs`.
* Nubs and configuration for SDSS-V at APO.
