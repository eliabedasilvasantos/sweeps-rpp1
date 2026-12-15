# Project Overview

## Identity

- **Project:** RPP-1 — Rocket Prototype Project
- **Organization:** SWEEPS Aerospace Technologies
- **Repository:** `sweeps-rpp1`
- **Stage:** concept, research and learning
- **Documentation baseline:** English, with a Portuguese getting-started guide

## Purpose

The RPP-1 is a conceptual experimental laboratory for learning and organizing knowledge around aerospace-related software and instrumentation topics. A rocket-shaped concept is used as a reference context for discussions, but the current work is limited to simulation, software, general sensor studies, synthetic data, image-processing exercises and controlled bench experiments.

The project provides a structured place to study:

- computational simulation;
- embedded software and microcontroller fundamentals;
- sensor categories and measurement records;
- telemetry concepts and data handling;
- image capture workflows and computer vision;
- experiment documentation and simple visualization.

## Why SWEEPS is organizing this project

SWEEPS Aerospace Technologies is a technology initiative in development. The RPP-1 is intended to build engineering practice and reusable knowledge. The company's long-term interest includes aerospace technology, drones and software, but this repository does not disclose or claim specific future products, nor does it claim that RPP-1 technology has already been transferred to another product.

## Physical and virtual learning environments

**Virtual work (initial focus):** code examples, synthetic sensor readings, CSV/JSON records, diagrams, offline analysis and local-image exercises. The Python sensor generator is the first implemented example.

**Physical bench work (future, subject to confirmation):** individual observation of suitable electronic components and sensors in a controlled, non-flight environment. No physical bench setup, purchased component or completed hardware test is confirmed by the source material currently available.

A virtual laboratory or dashboard was not located in the available files. It remains a possible future workspace, not an existing feature.

## How software and hardware may relate

A possible learning flow is: data source → collection software → local record or communication layer → computer → visualization and analysis. At first, the data source is synthetic. Future physical sensor experiments would need a separately reviewed hardware plan, verified electrical compatibility and clear identification of real readings.

## Current scope

**In scope:** beginner programming, synthetic sensor data, file formats, sensor concepts, microcontroller study, telemetry concepts, local image processing, documentation and controlled bench learning.

**Out of scope for this repository baseline:** propulsion, energetic materials, weaponization, rocket guidance, flight-control implementation and operational launch or flight instructions. No operational vehicle or flight capability is claimed.

## Evidence and status

Only the Python data generator and its sample CSV are marked implemented after execution checks recorded in `../09-testing/INITIAL_VERIFICATION.md`. Drawings and infographics are retained as concept references, not as validated drawings or test evidence. See `../02-requirements/SCOPE_AND_STATUS.md` and `../10-decisions-and-risks/DECISION_LOG.md` for unresolved items.
