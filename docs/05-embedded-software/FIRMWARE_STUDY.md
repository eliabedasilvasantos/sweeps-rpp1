# Embedded Software Study

**Status:** study plan only. No RPP-1 firmware is currently included.

## Possible responsibilities of future bench firmware

- read selected sensors in a controlled bench exercise;
- attach timestamps or sequence identifiers to readings;
- record basic device and read-error status;
- format data for a local record or a separately reviewed communication experiment;
- handle limited memory and power in a documented way;
- expose simple diagnostic output for learning and troubleshooting.

These are study objectives, not implemented functions. This repository baseline does not implement flight software, guidance or vehicle control.

## Beginner tool options

**Arduino-ESP32** is a reasonable first learning route if an ESP32-S3 board is eventually confirmed. Espressif's current documentation lists ESP32-S3 as supported and provides an Arduino IDE installation path through the Boards Manager. Read the official guide before installing: <https://docs.espressif.com/projects/arduino-esp32/en/latest/getting_started.html> and <https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html>.

**ESP-IDF** is Espressif's more direct development framework and a good later study route. It introduces a toolchain and build tools such as CMake and Ninja. The stable ESP32-S3 getting-started guide is: <https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/get-started/index.html>.

No toolchain installation is required for the Python example in this repository. Do not install embedded tools until the exact board is identified and its official board documentation has been checked.

## Suggested learning sequence

1. Learn variables, functions, conditions and loops in Python.
2. Learn the difference between a computer program and firmware running on a microcontroller.
3. Review the selected board's official pinout and electrical documentation when a board is confirmed.
4. Run a vendor-supported basic diagnostic example on a bench board.
5. Study one sensor interface at a time using its datasheet and compatible examples.
6. Record all observations in an experiment template.

## Important distinction

The ESP32-S3 is a microcontroller-based system-on-chip. It is suitable for many embedded tasks, but image processing and AI may require an external computer or another device depending on the model, memory, compute needs and latency requirements. No onboard AI capability is assumed here.
