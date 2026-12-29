"""Write native/TVS0500DRV.kicad_sym: TI TVS0500 5 V flat-clamp surge protection in WSON-6 2 x 2 mm (DRV),
for Margay's VBAT+ (Project-Margay #72 and #55).

Every pin is from TI's data sheet SLVSED2C (December 2017, revised November 2019): section 6, the DRV
package top view and the Pin Functions table: IN on 4, 5 and 6; GND on 1, 2, 3 and the exposed thermal
pad. The package outline's note 3 says the thermal pad must be soldered to the board.

The exposed pad is a GND pin of its own, numbered EP because the library's DRV0006A names its center pad
EP. Without that pin the center pad would join no net (NW-Status margay-v4-checks 1b, F4).

Electrical types, from the Pin Functions table:
- IN (I, "ESD and surge protected channel"): passive. The clamp neither drives nor loads the rail in the
  sense ERC means, and an input on a battery rail would be reported as undriven.
- GND (GND): power_in, all four.

The pins are placed as TI's top view draws them (GND 1, 2, 3 down the left with the exposed pad below
them; IN 6, 5, 4 down the right). Footprint: the library's DRV0006A, which is TI's DRV0006A land pattern
exactly (pads 0.45 x 0.30, pitch 0.65, rows 1.95, center pad 1.0 x 1.6 at 88 % paste; 1b, F4).

The symbol is drawn in KiCad's form with the library's conventions: 5.08 mm pins on a 2.54 mm grid,
1.524 mm pin names and numbers, the reference below the body.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'TVS0500DRV'
DATASHEET = 'https://www.ti.com/lit/ds/symlink/tvs0500.pdf'
DESCRIPTION = ('TVS0500 - 5 V flat-clamp surge protection device\\n\\n'
               'Characteristics:\\n\\n'
               '• Reverse stand-off (VRWM): 5 V\\n'
               '• Clamping: 9.2 V at 43 A, 8/20 µs (IEC 61000-4-5)\\n'
               '• Leakage at VRWM: 0.07 nA typical at 27°C, 6.5 nA typical at 85°C\\n'
               '• Capacitance: 155 pF\\n'
               '• Operating Temperature: -40°C to 125°C\\n\\n'
               'Data sheet SLVSED2C (November 2019)')
FOOTPRINT = 'nw-cold-silicon:DRV0006A'
MPN = 'TVS0500DRVR'
XL, XR, TOP, BOTTOM = -7.62, 7.62, 5.08, -7.62    # body edges
LEN = 5.08
# (number, name, electrical type, y); SLVSED2C Pin Functions; EP is the exposed thermal pad
LEFT = [('1', 'GND', 'power_in', 2.54), ('2', 'GND', 'power_in', 0), ('3', 'GND', 'power_in', -2.54),
        ('EP', 'GND', 'power_in', -5.08)]
RIGHT = [('6', 'IN', 'passive', 2.54), ('5', 'IN', 'passive', 0), ('4', 'IN', 'passive', -2.54)]
COUNT = 7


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
