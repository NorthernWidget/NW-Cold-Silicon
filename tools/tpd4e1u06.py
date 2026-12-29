"""Write native/TPD4E1U06DBV.kicad_sym: TI TPD4E1U06 quad-channel ESD protection in SOT-23-6 (DBV), for
Margay's terminal and USB clamps (Project-Margay #72 and #55).

Every pin is from TI's data sheet SLVSBQ9E (December 2012, revised October 2026): Figure 4-2 (DBV package,
6-pin SOT-23, top view) and Table 4-1 (Pin Functions). The DCK package (Figure 4-1) has the same numbers.

Electrical types, from Table 4-1's I/O column and its descriptions:
- D1+, D1-, D2+, D2- (I/O, "ESD protected channel"): passive. The clamp neither drives nor loads a line
  in the sense ERC means, and passive joins any net without a complaint.
- GND (GND, "Connect to ground"): power_in.
- NC (I/O, "No connect. Can be left floating, grounded, or connected to VCC"): passive, so that tying it
  to a supply is no ERC error; left open, it takes a no-connect flag. Its name is TI's; ST's USBLC6-4,
  the second source check 1b found pin for pin on the same land, calls pin 5 VBUS.

The pins are placed as Figure 4-2 draws them (D1+, GND, D2+ down the left; D1-, NC, D2- down the right).
Footprint: the library's DBV0006A, which is TI's DBV0006A land pattern exactly (pads 1.1 x 0.6, pitch
0.95, rows 2.6; NW-Status margay-v4-checks 1b, F2 and F3).

The symbol is drawn in KiCad's form with the library's conventions: 5.08 mm pins on a 2.54 mm grid,
1.524 mm pin names and numbers, the reference below the body.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'TPD4E1U06DBV'
DATASHEET = 'https://www.ti.com/lit/ds/symlink/tpd4e1u06.pdf'
DESCRIPTION = ('TPD4E1U06 - Quad-channel, high-speed ESD protection device\\n\\n'
               'Characteristics:\\n\\n'
               '• IEC 61000-4-2 level 4: ±15 kV contact, ±15 kV air gap\\n'
               '• IEC 61000-4-5 surge: 3 A (8/20 µs)\\n'
               '• Reverse stand-off: 5.5 V; DC breakdown 6.5 V minimum\\n'
               '• I/O capacitance: 0.8 pF (typical); leakage 10 nA (maximum)\\n'
               '• Operating Temperature: -40°C to 125°C\\n\\n'
               'Data sheet SLVSBQ9E (October 2026)')
FOOTPRINT = 'nw-cold-silicon:DBV0006A'
MPN = 'TPD4E1U06DBVR'
XL, XR, TOP, BOTTOM = -7.62, 7.62, 5.08, -5.08    # body edges
LEN = 5.08
# (number, name, electrical type, y); SLVSBQ9E Figure 4-2 and Table 4-1
LEFT = [('1', 'D1+', 'passive', 2.54), ('2', 'GND', 'power_in', 0), ('3', 'D2+', 'passive', -2.54)]
RIGHT = [('6', 'D1-', 'passive', 2.54), ('5', 'NC', 'passive', 0), ('4', 'D2-', 'passive', -2.54)]
COUNT = 6


def n(v):
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def prop(name, value, x, y, hide, size=(1.27, 1.27)):
    font = '\t\t\t\t\t(size %s %s)\n' % (n(size[0]), n(size[1]))
    return ('\t\t(property "%s" "%s"\n\t\t\t(at %s %s 0)\n\t\t\t(show_name no)\n\t\t\t(do_not_autoplace no)\n%s'
            '\t\t\t(effects\n\t\t\t\t(font\n%s\t\t\t\t)\n\t\t\t)\n\t\t)\n'
            % (name, value, n(x), n(y), '\t\t\t(hide yes)\n' if hide else '', font))


def pin(number, name, typ, x, y, angle):
    return ('\t\t\t(pin %s line\n\t\t\t\t(at %s %s %d)\n\t\t\t\t(length %s)\n'
            '\t\t\t\t(name "%s"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.524 1.524)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n'
            '\t\t\t\t(number "%s"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.524 1.524)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t)\n'
            % (typ, n(x), n(y), angle, n(LEN), name, number))


t = ('(kicad_symbol_lib\n\t(version 20251024)\n\t(generator "kicad_symbol_editor")\n\t(generator_version "10.0")\n'
     '\t(symbol "%s"\n\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n\t\t(in_pos_files yes)\n'
     '\t\t(duplicate_pin_numbers_are_jumpers no)\n' % NAME)
t += prop('Reference', 'U', 0, BOTTOM - 2.54, False, (1.778, 1.5113))
t += prop('Value', NAME, 0, TOP + 2.54, False, (1.778, 1.5113))
t += prop('Footprint', FOOTPRINT, 0, 0, True)
t += prop('Datasheet', DATASHEET, 0, 0, True)
t += prop('Description', DESCRIPTION, 0, 0, True)
t += prop('DIGIKEY', '', 0, 0, True)
t += prop('MF', 'TI', 0, 0, True)
t += prop('MPN', MPN, 0, 0, True)
t += '\t\t(symbol "%s_1_1"\n' % NAME
t += ('\t\t\t(rectangle\n\t\t\t\t(start %s %s)\n\t\t\t\t(end %s %s)\n\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n'
      '\t\t\t\t\t(type solid)\n\t\t\t\t)\n\t\t\t\t(fill\n\t\t\t\t\t(type none)\n\t\t\t\t)\n\t\t\t)\n'
      % (n(XL), n(TOP), n(XR), n(BOTTOM)))
used = []
for side, x, angle in ((LEFT, XL - LEN, 0), (RIGHT, XR + LEN, 180)):
    for number, name, typ, y in side:
        used.append(number)
        t += pin(number, name, typ, x, y, angle)
t += '\t\t)\n\t\t(embedded_fonts no)\n\t)\n)\n'
assert len(used) == len(set(used)) == COUNT, sorted(used)
out = os.path.join(REPO, 'native', NAME + '.kicad_sym')
open(out, 'w', encoding='utf-8').write(t)
# KiCad's own serializer has the last word on the form
r = subprocess.run(['kicad-cli', 'sym', 'upgrade', '--force', out], capture_output=True, text=True)
assert r.returncode == 0, r.stdout + r.stderr
print('wrote', out, '(%d pins)' % len(used))
