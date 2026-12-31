"""Write native/BAS70-05.kicad_sym: Vishay BAS70-05 common-cathode Schottky pair in SOT-23, for the
clock's backup supply on Margay v4 and Okapi (NW-Status margay-v4-checks, HANDOFF-2026-12-31.md and
8-clock-supply.md; Project-Margay #70, Project-Okapi #52).

Every pin is from Vishay's data sheet "BAS70-00 to BAS70-06", document 86402, Rev. 1.3 (17-Sep-2026),
page 1: the BAS70-05 top-view figure draws an anode on pin 1, an anode on pin 2 and both cathodes on
pin 3, and the parts table names the circuit "Common cathode" (marking 75G).

Electrical types: all three pins passive, as the library's other diodes are, so that a diode-OR of two
supplies onto one rail raises no ERC error.

A1 is on the left and A2 on the right, where the library's BAT54C (the same circuit in the same package)
has them; C is at the top, one grid tick higher than the BAT54C's, so that its number clears the diodes.
Footprint: the library's
SOT23-3, whose pads 1 and 2 are the two on one side and pad 3 the single one opposite, as Vishay's top
view numbers them. The land has not been compared with Vishay's package drawing dimension by dimension.
MPN is the AEC-Q101 grade on the 7 inch reel.

The symbol is drawn in KiCad's form with the library's conventions: 2.54 mm pins on a 2.54 mm grid,
1.524 mm pin numbers, pin names hidden.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'BAS70-05'
DATASHEET = 'https://www.vishay.com/docs/86402/bas70.pdf'
DESCRIPTION = ('BAS70-05 - 70 V small-signal Schottky diode pair, common cathode, SOT-23\\n\\n'
               'Characteristics:\\n\\n'
               '• Repetitive peak reverse voltage: 70 V\\n'
               '• Forward continuous current: 200 mA\\n'
               '• Forward voltage: 410 mV maximum at 1 mA; 1 V maximum at 15 mA\\n'
               '• Leakage current: 20 nA typical, 100 nA maximum at 50 V\\n'
               '• Operating Temperature: -55°C to 125°C\\n\\n'
               'Data sheet Vishay 86402 Rev. 1.3 (17-Sep-2026)')
FOOTPRINT = 'nw-cold-silicon:SOT23-3'
MPN = 'BAS70-05-HE3_A-08'
DIGIKEY = '112-BAS70-05-HE3_A-08CT-ND'
LEN = 2.54
# (number, name, x, y, angle); Vishay 86402 page 1, BAS70-05 top view
PINS = [('1', 'A1', -5.08, 0, 0), ('2', 'A2', 5.08, 0, 180), ('3', 'C', 0, 5.08, 270)]
COUNT = 3
H = 1.016          # half height of a diode triangle and of its cathode bar
TIP = 0.762        # distance from the common node to each cathode bar


def n(v):
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def prop(name, value, x, y, hide, size=(1.27, 1.27)):
    font = '\t\t\t\t\t(size %s %s)\n' % (n(size[0]), n(size[1]))
    return ('\t\t(property "%s" "%s"\n\t\t\t(at %s %s 0)\n\t\t\t(show_name no)\n\t\t\t(do_not_autoplace no)\n%s'
            '\t\t\t(effects\n\t\t\t\t(font\n%s\t\t\t\t)\n\t\t\t)\n\t\t)\n'
            % (name, value, n(x), n(y), '\t\t\t(hide yes)\n' if hide else '', font))


def pin(number, name, x, y, angle):
    return ('\t\t\t(pin passive line\n\t\t\t\t(at %s %s %d)\n\t\t\t\t(length %s)\n'
            '\t\t\t\t(name "%s"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.524 1.524)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n'
            '\t\t\t\t(number "%s"\n\t\t\t\t\t(effects\n\t\t\t\t\t\t(font\n\t\t\t\t\t\t\t(size 1.524 1.524)\n\t\t\t\t\t\t)\n\t\t\t\t\t)\n\t\t\t\t)\n\t\t\t)\n'
            % (n(x), n(y), angle, n(LEN), name, number))


def poly(points, fill='none'):
    pts = ''.join('\t\t\t\t\t(xy %s %s)\n' % (n(x), n(y)) for x, y in points)
    return ('\t\t\t(polyline\n\t\t\t\t(pts\n%s\t\t\t\t)\n\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n'
            '\t\t\t\t\t(type solid)\n\t\t\t\t)\n\t\t\t\t(fill\n\t\t\t\t\t(type %s)\n\t\t\t\t)\n\t\t\t)\n' % (pts, fill))


t = ('(kicad_symbol_lib\n\t(version 20251024)\n\t(generator "kicad_symbol_editor")\n\t(generator_version "10.0")\n'
     '\t(symbol "%s"\n\t\t(pin_names\n\t\t\t(offset 1.016)\n\t\t\t(hide yes)\n\t\t)\n'
     '\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n\t\t(in_pos_files yes)\n'
     '\t\t(duplicate_pin_numbers_are_jumpers no)\n' % NAME)
t += prop('Reference', 'D', 0, -3.81, False, (1.778, 1.5113))
t += prop('Value', NAME, 0, -6.35, False, (1.778, 1.5113))
t += prop('Footprint', FOOTPRINT, 0, 0, True)
t += prop('Datasheet', DATASHEET, 0, 0, True)
t += prop('Description', DESCRIPTION, 0, 0, True)
t += prop('DIGIKEY', DIGIKEY, 0, 0, True)
t += prop('MF', 'Vishay', 0, 0, True)
t += prop('MPN', MPN, 0, 0, True)
t += '\t\t(symbol "%s_1_1"\n' % NAME
for s in (-1, 1):   # the left diode and its mirror image: anode outside, cathode bar towards the common node
    t += poly([(s * LEN, H), (s * LEN, -H), (s * TIP, 0), (s * LEN, H)])   # triangle, base at the pin end
    t += poly([(s * TIP, H), (s * TIP, -H)])                               # cathode bar
    t += poly([(s * TIP, 0), (0, 0)])                                      # to the common node
t += poly([(0, LEN), (0, 0)])                                              # the common node up to pin 3
t += ('\t\t\t(circle\n\t\t\t\t(center 0 0)\n\t\t\t\t(radius 0.254)\n\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n'
      '\t\t\t\t\t(type solid)\n\t\t\t\t)\n\t\t\t\t(fill\n\t\t\t\t\t(type outline)\n\t\t\t\t)\n\t\t\t)\n')
used = []
for number, name, x, y, angle in PINS:
    used.append(number)
    t += pin(number, name, x, y, angle)
t += '\t\t)\n\t\t(embedded_fonts no)\n\t)\n)\n'
assert len(used) == len(set(used)) == COUNT, sorted(used)
out = os.path.join(REPO, 'native', NAME + '.kicad_sym')
open(out, 'w', encoding='utf-8').write(t)
# KiCad's own serializer has the last word on the form
r = subprocess.run(['kicad-cli', 'sym', 'upgrade', '--force', out], capture_output=True, text=True)
assert r.returncode == 0, r.stdout + r.stderr
print('wrote', out, '(%d pins)' % len(used))
