# RPP-1A Embedded Software and Electronics Firmware

**Status:** development plan. No complete RPP-1A electronics firmware set is currently included in this repository.

## Repository objective

As the RPP-1A electronics are defined and implemented, this repository is intended to contain the source code used to program all electronic subsystems within the approved project scope. Each firmware component must be documented and versioned.

## Planned software responsibilities

Depending on the electronic components eventually selected and verified, firmware work may include:
- basic device initialization and diagnostics;
- reading compatible bench sensors;
- attaching timestamps or sequence identifiers to records;
- recording data quality and read-error status;
- formatting measurements for local storage or reviewed data transfer;
- reporting firmware version and configuration;
- handling errors in a predictable and documented way.

These are planned responsibilities, not implemented features. No flight software, guidance or vehicle-control functionality is included.

## Firmware documentation requirements

Each future firmware module should document:
- target board and exact hardware revision;
- development framework and version;
- compiler/toolchain version;
- dependencies and licenses;
- supported interfaces and assumptions;
- build and flash prerequisites;
- test method and observed result;
- known limitations and unresolved issues.

Do not publish pin mappings, electrical connections or configuration assumptions until the exact hardware has been selected and compatibility has been reviewed.

## Suggested development practices

1. Keep hardware-independent logic separate from device-specific drivers.
2. Use clear interfaces and small modules.
3. Check input ranges and error states.
4. Keep diagnostic logs useful but free of secrets and personal data.
5. Record firmware versions in experiment datasets.
6. Test modules in a controlled bench environment before integration.
7. Never infer physical-system behavior from a firmware unit test.

## Toolchain selection

The firmware framework has not been finalized. Select it only after the target development board is confirmed. Consult the board and framework's official documentation rather than relying on unverified pinouts or copied configuration snippets.

The existing Python example can run without an embedded toolchain or physical hardware.
