# LFO (Low Frequency Oscillator) Module

## Module Specifications

### Outputs
- **Triangle wave**: ±5V bipolar, buffered, ~1kΩ output impedance
- **Square wave**: ±5V bipolar, buffered, ~1kΩ output impedance
- Each output on separate pin header with GND

### Frequency Range
- **Low range**: ~0.1Hz to ~20Hz (6 second cycle to 20Hz)
- **High range** (with switch): ~20Hz to ~500Hz (audio rate)
- Range switch: SPDT toggle or slide switch

### Inputs
- **Rate CV input**: ±5V bipolar, ~100kΩ input impedance
- Pin header with GND

### Manual Controls
- **Rate/Frequency pot**: Manual frequency control (10kΩ or 100kΩ linear taper)
- **CV Amount pot**: Attenuverter (-100% to +100%, center = no CV effect)
- **Range switch**: LFO / Audio toggle

### Circuit Topology
- **Integrator**: Op-amp 1 (TL084) - generates triangle wave core
- **Comparator**: Op-amp 2 (TL084) - generates square wave and controls integrator direction
- **Triangle buffer**: Op-amp 3 (TL084) - buffered triangle output
- **Square buffer**: Op-amp 4 (TL084) - buffered square output

### Power
- **Supply**: ±15V from bus strips
- **Current**: <50mA typical (TL084 ~10mA + buffers)
- **Decoupling**: 100nF ceramic capacitors on ±15V pins

### Physical Layout
- **Board**: 51x89mm solderable breadboard (30 rows)
- **IC**: 1x TL084 (14-pin DIP, uses 7 rows)
- **Remaining rows**: 23 rows for passives, headers, pots

---

## Circuit Design

### Triangle/Square Core (Classic Integrator-Comparator)

This LFO uses the classic triangle-square wave generator topology:

1. **Integrator Stage** (Op-amp 1):
   - Integrates constant current to create rising/falling ramps
   - Output is triangle wave
   - Frequency controlled by integration time constant (R×C)

2. **Comparator Stage** (Op-amp 2):
   - Compares triangle wave to threshold voltages
   - Outputs square wave
   - Switches integrator direction when thresholds are crossed
   - Creates positive feedback loop for oscillation

3. **Output Buffers** (Op-amps 3 & 4):
   - Unity gain buffers prevent loading of core oscillator
   - Low output impedance (~1kΩ) for driving multiple destinations
   - Protection for core circuit

### Frequency Control

**Manual Rate Control:**
- Potentiometer varies integration current or capacitance
- Logarithmic response preferable for musical frequency spacing

**CV Control with Attenuverter:**
- CV input summed with manual control
- Attenuverter allows bipolar modulation (speed up OR slow down)
- High input impedance (~100kΩ) won't load CV sources

**Range Switch:**
- Switches integrating capacitor value
- Low range: Larger cap (~10µF) for ~0.1-20Hz
- High range: Smaller cap (~100nF) for ~20-500Hz

---

## Component Selection

### Active Components
- **U1**: TL084CN (14-pin DIP quad op-amp)
  - Pins 4, 11: Power (±15V)
  - Decoupling: 100nF ceramic caps close to pins

### Frequency-Determining Components
- **Integration capacitor**:
  - Low range: 10µF electrolytic or film
  - High range: 100nF film or ceramic
- **Integration resistor**: TBD based on desired frequency range
- **Timing resistors**: TBD

### Input/Output
- **Pin headers**: 2.54mm pitch single-row
  - Power input: 3-pin (+15V, GND, -15V)
  - CV input: 2-pin (CV, GND)
  - Triangle output: 2-pin (Signal, GND)
  - Square output: 2-pin (Signal, GND)

### Controls
- **Rate pot**: 100kΩ linear (B100K) through-hole
- **CV Amount pot**: 100kΩ linear (B100K) through-hole
- **Range switch**: SPDT slide or toggle switch

---

## Schematic

*To be added: KiCad schematic*

---

## PCB Layout (Breadboard)

*To be added: Component placement diagram for 30-row solderable breadboard*

---

## Theory of Operation

### How It Works

1. **Initial state**: Integrator begins ramping in one direction (say, positive)

2. **Triangle generation**: Integrator creates linear ramp, output voltage increases

3. **Threshold detection**: When triangle reaches upper threshold, comparator flips

4. **Direction reversal**: Comparator output switches, reversing integrator direction

5. **Downward ramp**: Integrator now creates negative-going ramp

6. **Lower threshold**: When triangle reaches lower threshold, comparator flips again

7. **Cycle repeats**: Creates continuous triangle wave with square wave byproduct

### Frequency Equation

For a basic triangle-square generator:

```
f = 1 / (4 × R × C × (Vthreshold / Vcc))
```

Where:
- R = Integration resistor
- C = Integration capacitor
- Vthreshold = Comparator switching voltage
- Vcc = Supply voltage

*Detailed calculation to be added with actual component values*

---

## Build Guide

*To be added: Step-by-step assembly instructions*

---

## Testing and Calibration

*To be added: Test procedures and calibration steps*

---

## Future Enhancements

Possible additions for future revisions:
- Additional waveform outputs (ramp up, ramp down, sine approximation)
- Voltage-controlled amplitude
- Reset/sync input for phase-locking
- LED rate indicator
- Fine/coarse frequency controls
