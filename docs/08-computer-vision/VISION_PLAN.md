# Computer Vision and AI Study Plan

**Status:** planned learning area. No RPP-1 model is trained, deployed, validated or embedded.

## Initial path

1. Start with local images already available on the computer or clearly licensed sample images.
2. Record each image's origin and any license or usage conditions.
3. Learn basic image properties: dimensions, color channels and file formats.
4. Perform simple offline operations such as loading, resizing, cropping and displaying an image.
5. Only after those basics, evaluate an existing computer-vision model on suitable data and document its limitations.
6. Compare computer-side processing with the feasibility of a future embedded approach only after requirements are known.

## Data and evidence

A processed image is not automatically a validated result. Record the source image, software/library version, parameters, output and limitations. Do not claim that a model is trained or accurate without a documented dataset and evaluation process.

## Hardware considerations

The ESP32-S3 is a microcontroller-based system-on-chip. Image processing or AI may need an external computer or other compute hardware depending on model size, memory, speed and power requirements. No decision about onboard processing has been made.

## Scope boundary

This section concerns offline educational image processing and analysis. It does not define a real-time targeting, tracking, guidance or flight-control system.
