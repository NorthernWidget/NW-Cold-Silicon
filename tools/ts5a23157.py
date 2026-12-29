"""Write native/TS5A23157DGS.kicad_sym: TI TS5A23157 dual 10-ohm SPDT analog switch in VSSOP-10 (DGS),
for a switched SCL on Margay (Project-Margay #40, one of its options).

Every pin is from TI's data sheet SCDS165F (May 2004, revised January 2019): section 5, the DGS package
(10-pin VSSOP, top view) and the Pin Functions table. The RSE (UQFN) package has the same numbers.

Electrical types, from the Pin Functions I/O column and its descriptions:
- IN1, IN2 (I, "Select pin for switch 1/2"): input.
- NO1, NC1, COM1, NO2, NC2, COM2 (I/O): passive. An analog switch passes whatever drives the line and
  drives nothing itself.
- V+ ("Power supply pin") and GND: power_in.

The pins are placed as TI's top view draws them (IN1, NO1, GND, NO2, IN2 down the left; COM1, NC1, V+,
NC2, COM2 down the right). Footprint: the library's VSSOP_10, which is TI's DGS0010A land pattern exactly
(pads 0.3 x 1.45, pitch 0.5, rows 4.4; NW-Status margay-v4-checks 1b, F9).

The symbol is drawn in KiCad's form with the library's conventions: 5.08 mm pins on a 2.54 mm grid,
1.524 mm pin names and numbers, the reference below the body.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'TS5A23157DGS'
DATASHEET = 'https://www.ti.com/lit/ds/symlink/ts5a23157.pdf'
DESCRIPTION = ('TS5A23157 - Dual 10-ohm SPDT analog switch\\n\\n'
               'Characteristics:\\n\\n'
               '• V+: 1.65 V to 5.5 V\\n'
               '• Switch I/O: 0 V to V+; control inputs to 5.5 V (5 V tolerant)\\n'
               '• Break-before-make switching\\n'
               '• Operating Temperature: -40°C to 125°C\\n\\n'
               'Data sheet SCDS165F (January 2019)')
FOOTPRINT = 'nw-cold-silicon:VSSOP_10'
MPN = 'TS5A23157DGSR'
XL, XR, TOP, BOTTOM = -7.62, 7.62, 7.62, -7.62    # body edges
LEN = 5.08
# (number, name, electrical type, y); SCDS165F Pin Functions, DGS
LEFT = [('1', 'IN1', 'input', 5.08), ('2', 'NO1', 'passive', 2.54), ('3', 'GND', 'power_in', 0),
        ('4', 'NO2', 'passive', -2.54), ('5', 'IN2', 'input', -5.08)]
RIGHT = [('10', 'COM1', 'passive', 5.08), ('9', 'NC1', 'passive', 2.54), ('8', 'V+', 'power_in', 0),
         ('7', 'NC2', 'passive', -2.54), ('6', 'COM2', 'passive', -5.08)]
COUNT = 10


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
