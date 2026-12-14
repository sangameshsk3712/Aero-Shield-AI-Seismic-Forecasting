# Aero-Shield AI: Seismic Signal-Processing Prototype

A low-cost engineering and environmental-technology prototype exploring whether low-frequency vibration features could be used in a future landslide-monitoring pipeline.

> **Safety and status:** This is not a validated seismic early-warning system. The current script generates a simulated 3.5 Hz signal and applies a simple FFT peak/amplitude heuristic; it does not read from or validate a MEMS sensor array, forecast a landslide, or establish a real-world warning threshold. Do not use it for evacuation or public-safety decisions.

## Current implementation

- Python with NumPy and SciPy's FFT routines
- A 100 Hz sample-rate assumption and two-second signal window
- Peak-frequency inspection, including an illustrative 1–5 Hz band
- Simulated signal generation for demonstrating the analysis path

The ₹10,000 budget is a design constraint from the project concept, not a verified bill of materials for a tested distributed system. The bound UDP socket in the current script is not a validated sensor-ingestion pipeline.

## Run the simulation

Install dependencies:

```bash
python -m pip install numpy scipy
```

Review the network bind address near the top of `aero_shield_server.py` before running; it currently uses a fixed private-network address.

```bash
python aero_shield_server.py
```

Stop with `Ctrl+C`.

## Next validation steps

A credible field system would require calibrated sensor hardware, documented sampling and filtering, representative labeled field data, false-alarm and missed-event analysis, independent geotechnical review, and a fail-safe warning design. None of those validations are provided by this prototype.
