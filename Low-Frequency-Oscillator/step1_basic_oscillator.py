#!/usr/bin/env python3
"""
Step 1: Basic Triangle/Square Wave Oscillator Core
LFO for Pico-Synth Project
"""

import schemdraw
import schemdraw.elements as elm

# Create drawing
with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=11, font='sans-serif')

    # Title
    d += elm.Label().label('Step 1: Basic Triangle/Square Oscillator', fontsize=14, loc='top')

    # Comparator (left op-amp)
    d += (op1 := elm.Opamp().label('U1A\nComparator', loc='center', ofst=0))

    # Comparator positive feedback (R2)
    d += elm.Line().at(op1.in1).left(0.3)
    d += elm.Line().down(0.5)
    d += (r2 := elm.Resistor().right(1.5).label('R2\n100k', loc='bottom'))
    d += elm.Line().up(0.5)
    d += (comp_out := elm.Line().right(0.5))
    d += (square_label := elm.Label().label('SQUARE OUT\n±13V', loc='right'))

    # Comparator negative input from triangle
    d += (comp_neg := elm.Line().at(op1.in2).left(1))
    d += (r3 := elm.Resistor().down(1.5).label('R3\n47k', loc='left'))
    d += (tri_fb := elm.Line().right(0.5))

    # R1 from comparator output to integrator input
    d += elm.Line().at(comp_out.end).down(0.5)
    d += (r1 := elm.Resistor().right(2).label('R1\n100k', loc='top'))

    # Integrator (right op-amp)
    d += (int_neg := elm.Line().down(0.5))
    d += (op2 := elm.Opamp().anchor('in2').flip().label('U1B\nIntegrator', loc='center', ofst=0))

    # Integrator positive input to ground
    d += elm.Line().at(op2.in1).right(0.3)
    d += elm.Ground()

    # Integrator feedback capacitor (C1)
    d += elm.Line().at(int_neg.end).up(1.5)
    d += (c1 := elm.Capacitor().right(1.5).label('C1\n1µF', loc='top'))
    d += elm.Line().down(1.5)
    d += (int_out := elm.Line().right(0.5))
    d += (tri_label := elm.Label().label('TRIANGLE OUT\n±5V', loc='right'))

    # Triangle feedback to comparator input
    d += elm.Line().at(int_out.end).down(2)
    d += elm.Line().left(4)
    d += elm.Line().up(0.5).to(tri_fb.end)

    # Power supply indicators
    d += elm.Line().at(op1.vs).up(0.3).linestyle(':')
    d += elm.Label().label('+15V', loc='top')
    d += elm.Line().at(op1.vd).down(0.3).linestyle(':')
    d += elm.Label().label('-15V', loc='bottom')

    d += elm.Line().at(op2.vs).up(0.3).linestyle(':')
    d += elm.Label().label('+15V', loc='top')
    d += elm.Line().at(op2.vd).down(0.3).linestyle(':')
    d += elm.Label().label('-15V', loc='bottom')

    # Add note box
    d.move(0, -5)
    d += elm.Label().label(
        'Theory: Comparator switches ±13V → charges C1 through R1 →\n' +
        'creates triangle ramp. When triangle crosses threshold (set by\n' +
        'R2/R3), comparator flips, reversing ramp direction. Oscillates!',
        fontsize=9, halign='left'
    )

    # Component list
    d.move(0, -2)
    d += elm.Label().label(
        'Parts needed:\n' +
        '• TL084 IC\n' +
        '• R1, R2: 100kΩ\n' +
        '• R3: 47kΩ\n' +
        '• C1: 1µF (ceramic or film)\n' +
        '• 2x 100nF decoupling caps (not shown)',
        fontsize=9, halign='left'
    )

    # Save to file
    d.save('step1_basic_oscillator.svg')

print("✓ Schematic generated successfully!")
print("\nFile created:")
print("  - step1_basic_oscillator.svg")
print("\nExpected frequency: ~2-3 Hz")
print("Expected output amplitude: Triangle ±5V, Square ±13V")
