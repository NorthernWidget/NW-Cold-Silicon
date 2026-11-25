"""Write native/SC16IS752IPW.kicad_sym: NXP SC16IS752 dual UART with I2C-bus/SPI interface, TSSOP28.

Every pin is from the data sheet SC16IS752_SC16IS762, Rev. 9.1 (5 February 2025): the numbers from
Figure 2 (pin configuration for TSSOP28), the names and types from Table 2 (pin description). A name
carries an overbar where the data sheet prints one. The two-mode pins keep both names, as Table 2 gives
them (CS/A0, SI/A1, SCL/SCLK, I2C/SPI).

Electrical types, from Table 2's Type column and its descriptions:
- I pins are inputs and O pins outputs.
- IRQ is "open-drain, active LOW" and needs an external resistor to VDD (1 kOhm at 3.3 V): open_collector.
- SO is "a 3-stateable output pin" in SPI mode, and in I2C-bus mode it "is undefined and must be left as
  not connected": tri_state.
- SDA and the eight GPIO pins are I/O: bidirectional.
- VDD and VSS: power_in.

The symbol is drawn in KiCad's form with the library's conventions: 5.08 mm pins on a 2.54 mm grid,
1.524 mm pin names and numbers, the reference below the body. Host interface, reset and clock are on
the left, and the two UART channels with their GPIO pins on the right.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'SC16IS752IPW'
FOOTPRINT = 'nw-cold-silicon:TSSOP28'
DATASHEET = 'https://www.nxp.com/docs/en/data-sheet/SC16IS752_SC16IS762.pdf'
DESCRIPTION = ('SC16IS752 - Dual UART with I2C-bus/SPI interface, 64-byte transmit and receive FIFOs\\n\\n'
               'Characteristics:\\n\\n'
               '• VDD: 2.5 V or 3.3 V (absolute maximum 4.6 V)\\n'
               '• Inputs: 5.5 V tolerant with VDD present, 4.6 V with no supply\\n'
               '• Sleep current: 25 µA typical\\n'
               '• Clock: crystal to 24 MHz, or external clock on XTAL1 (XTAL2 open)\\n'
               '• I2C address: 0x48 to 0x57 (7-bit), set by A1 and A0\\n'
               '• Operating Temperature: -40°C to 95°C at 3.3 V\\n\\n'
               'Data sheet SC16IS752_SC16IS762 Rev. 9.1 (5 February 2025)')
XL, XR = -15.24, 15.24      # body edges
TOP, BOTTOM = 22.86, -25.4
LEN = 5.08
# (number, name, type, y); KiCad draws an overbar over ~{...}
LEFT = [
    ('8', 'VDD', 'power_in', 20.32),
    ('9', 'I2C/~{SPI}', 'input', 15.24),
    ('10', '~{CS}/A0', 'input', 12.7),
    ('11', 'SI/A1', 'input', 10.16),
    ('12', 'SO', 'tri_state', 7.62),
    ('13', 'SCL/SCLK', 'input', 2.54),
    ('14', 'SDA', 'bidirectional', 0),
    ('15', '~{IRQ}', 'open_collector', -5.08),
    ('5', '~{RESET}', 'input', -7.62),
    ('6', 'XTAL1', 'input', -12.7),
    ('7', 'XTAL2', 'output', -15.24),
    ('22', 'VSS', 'power_in', -22.86),
]
RIGHT = [
    ('3', 'TXA', 'output', 20.32),
    ('4', 'RXA', 'input', 17.78),
    ('1', '~{RTSA}', 'output', 15.24),
    ('2', '~{CTSA}', 'input', 12.7),
    ('25', 'GPIO4/~{DSRA}', 'bidirectional', 7.62),
    ('26', 'GPIO5/~{DTRA}', 'bidirectional', 5.08),
    ('27', 'GPIO6/~{CDA}', 'bidirectional', 2.54),
    ('28', 'GPIO7/~{RIA}', 'bidirectional', 0),
    ('23', 'TXB', 'output', -5.08),
    ('24', 'RXB', 'input', -7.62),
    ('17', '~{RTSB}', 'output', -10.16),
    ('16', '~{CTSB}', 'input', -12.7),
    ('18', 'GPIO0/~{DSRB}', 'bidirectional', -15.24),
    ('19', 'GPIO1/~{DTRB}', 'bidirectional', -17.78),
    ('20', 'GPIO2/~{CDB}', 'bidirectional', -20.32),
    ('21', 'GPIO3/~{RIB}', 'bidirectional', -22.86),
]
assert sorted(int(p[0]) for p in LEFT + RIGHT) == list(range(1, 29)), 'every pin 1 to 28, once'


def n(v):
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def prop(name, value, x, y, hide, size=(1.27, 1.27), bold=False):
    font = '\t\t\t\t\t(size %s %s)\n' % (n(size[0]), n(size[1]))
    if bold:
        font += '\t\t\t\t\t(thickness 0.254)\n\t\t\t\t\t(bold yes)\n'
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
t += prop('MF', 'NXP', 0, 0, True)
t += prop('MPN', 'SC16IS752IPW,128', 0, 0, True)
t += '\t\t(symbol "%s_1_1"\n' % NAME
t += ('\t\t\t(rectangle\n\t\t\t\t(start %s %s)\n\t\t\t\t(end %s %s)\n\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n'
      '\t\t\t\t\t(type solid)\n\t\t\t\t)\n\t\t\t\t(fill\n\t\t\t\t\t(type none)\n\t\t\t\t)\n\t\t\t)\n'
      % (n(XL), n(TOP), n(XR), n(BOTTOM)))
for number, name, typ, y in LEFT:
    t += pin(number, name, typ, XL - LEN, y, 0)
for number, name, typ, y in RIGHT:
    t += pin(number, name, typ, XR + LEN, y, 180)
t += '\t\t)\n\t\t(embedded_fonts no)\n\t)\n)\n'

out = os.path.join(REPO, 'native', NAME + '.kicad_sym')
open(out, 'w', encoding='utf-8').write(t)
# KiCad's own serializer has the last word on the form
r = subprocess.run(['kicad-cli', 'sym', 'upgrade', '--force', out], capture_output=True, text=True)
assert r.returncode == 0, r.stdout + r.stderr
print('wrote', out, '(%d pins)' % (len(LEFT) + len(RIGHT)))
