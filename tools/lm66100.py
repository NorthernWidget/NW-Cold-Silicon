"""Write native/LM66100DCK.kicad_sym: TI LM66100 ideal diode in SC-70-6 (DCK), for Margay's power path
(Project-Margay #66, U_A and U_B).

Every pin is from TI's data sheets, which give the same table: LM66100, SLVSEZ8A (March 2019, revised
June 2019), section 5 (the DCK top-view figure and Pin Functions, page 3), and LM66100-Q1, SLVSGD6A
(November 2021, revised March 2022), Figure 5-1 and Table 5-1. CE carries the overbar both print; ST does
not, though both call it active-low.

Electrical types, from the I/O column and its descriptions:
- VIN (I, "Device input") and GND: power_in.
- VOUT (O, "Device output"): power_out. Two of them ORed onto one rail is an ERC error by KiCad's rules,
  as Okapi's switch pairs are.
- CE (I, "Active-low chip enable ... Do not leave floating"): input.
- ST (O, "Active-low open-drain output"): open_collector.
- N/C ("Not internally connected, can be tied to GND or left floating"): passive, so that tying it to GND
  is no ERC error; left open, it takes a no-connect flag.

The pins are placed as TI's top view draws them (VIN, GND, CE down the left; VOUT, ST, N/C down the
right), which also runs the current left to right. Footprint: the library's DCK_R-PDSO-G6, which is TI's
DCK0006A land pattern exactly (pads 0.4 x 0.9, pitch 0.65, rows 2.2; NW-Status margay-v4-checks 1b, F1).
MPN is the automotive grade #66 names; LM66100DCKR is the same die and pins.

The symbol is drawn in KiCad's form with the library's conventions: 5.08 mm pins on a 2.54 mm grid,
1.524 mm pin names and numbers, the reference below the body.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'LM66100DCK'
DATASHEET = 'https://www.ti.com/lit/ds/symlink/lm66100-q1.pdf'
DESCRIPTION = ('LM66100 - 5.5 V, 1.5 A, 79 mOhm low-IQ ideal diode with input polarity protection\\n\\n'
               'Characteristics:\\n\\n'
               '• VIN: 1.5 V to 5.5 V; reverse standoff on VIN to -6 V (absolute maximum)\\n'
               '• Continuous current: 1.5 A\\n'
               '• RON: 79 mOhm at 5 V, 91 mOhm at 3.6 V, 141 mOhm at 1.8 V (typical)\\n'
               '• IQ: 150 nA at 3.6 V; shutdown 120 nA (typical)\\n'
               '• Operating Temperature: -40°C to 125°C (LM66100-Q1, grade 1)\\n\\n'
               'Data sheets SLVSEZ8A (LM66100, June 2019) and SLVSGD6A (LM66100-Q1, March 2022)')
FOOTPRINT = 'nw-cold-silicon:DCK_R-PDSO-G6'
MPN = 'LM66100QDCKRQ1'
XL, XR, TOP, BOTTOM = -7.62, 7.62, 5.08, -5.08    # body edges
LEN = 5.08
# (number, name, electrical type, y); SLVSEZ8A Pin Functions, SLVSGD6A Table 5-1
LEFT = [('1', 'VIN', 'power_in', 2.54), ('2', 'GND', 'power_in', 0), ('3', '~{CE}', 'input', -2.54)]
RIGHT = [('6', 'VOUT', 'power_out', 2.54), ('5', 'ST', 'open_collector', 0), ('4', 'N/C', 'passive', -2.54)]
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
