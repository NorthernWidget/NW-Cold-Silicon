"""Write native/SC16IS752IPW.kicad_sym and native/SC16IS752IBS.kicad_sym: NXP SC16IS752 dual UART with
I2C-bus/SPI interface, in TSSOP28 and in HVQFN32.

Every pin is from the data sheet SC16IS752_SC16IS762, Rev. 9.1 (5 February 2025): the numbers from
Figure 2 (pin configuration for TSSOP28), Figure 3 (HVQFN32) and Table 2's two Pin columns, the names and
types from Table 2 (pin description). A name carries an overbar where the data sheet prints one. The
two-mode pins keep both names, as Table 2 gives them (CS/A0, SI/A1, SCL/SCLK, I2C/SPI).

Electrical types, from Table 2's Type column and its descriptions:
- I pins are inputs and O pins outputs.
- IRQ is "open-drain, active LOW" and needs an external resistor to VDD (1 kOhm at 3.3 V): open_collector.
- SO is "a 3-stateable output pin" in SPI mode, and in I2C-bus mode it "is undefined and must be left as
  not connected": tri_state.
- SDA and the eight GPIO pins are I/O: bidirectional.
- VDD and VSS: power_in.

The HVQFN32 has three VDD pins (5, 13, 28), three VSS pins (12, 21, 29) and a center pad that "should be
connected to ground" (Table 2, note 4): seven supply pins, each drawn. Its footprint is the library's
MLF32-5X5, whose center pad is named TH: body 5 x 5 mm, pitch 0.5 mm, lands 0.7 x 0.3 mm, center pad
3.1 x 3.1 mm, against the data sheet's SOT617-1 (Figure 38: body 4.9 to 5.1, e 0.5, b 0.18 to 0.30,
L 0.3 to 0.5, center pad 2.95 to 3.25, JEDEC MO-220).

The symbols are drawn in KiCad's form with the library's conventions: 5.08 mm pins on a 2.54 mm grid,
1.524 mm pin names and numbers, the reference below the body. Host interface, reset and clock are on
the left, and the two UART channels with their GPIO pins on the right.

Run from the repository root, then rerun tools/build.py.
"""
import os, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
LEN = 5.08
TYPES = {   # name: electrical type; KiCad draws an overbar over ~{...}
    'VDD': 'power_in', 'VSS': 'power_in', 'I2C/~{SPI}': 'input', '~{CS}/A0': 'input', 'SI/A1': 'input',
    'SO': 'tri_state', 'SCL/SCLK': 'input', 'SDA': 'bidirectional', '~{IRQ}': 'open_collector',
    '~{RESET}': 'input', 'XTAL1': 'input', 'XTAL2': 'output',
    'TXA': 'output', 'RXA': 'input', '~{RTSA}': 'output', '~{CTSA}': 'input',
    'TXB': 'output', 'RXB': 'input', '~{RTSB}': 'output', '~{CTSB}': 'input',
    'GPIO0/~{DSRB}': 'bidirectional', 'GPIO1/~{DTRB}': 'bidirectional', 'GPIO2/~{CDB}': 'bidirectional',
    'GPIO3/~{RIB}': 'bidirectional', 'GPIO4/~{DSRA}': 'bidirectional', 'GPIO5/~{DTRA}': 'bidirectional',
    'GPIO6/~{CDA}': 'bidirectional', 'GPIO7/~{RIA}': 'bidirectional',
}
# the right side is the same in both packages: (name, y)
RIGHT = [
    ('TXA', 20.32), ('RXA', 17.78), ('~{RTSA}', 15.24), ('~{CTSA}', 12.7),
    ('GPIO4/~{DSRA}', 7.62), ('GPIO5/~{DTRA}', 5.08), ('GPIO6/~{CDA}', 2.54), ('GPIO7/~{RIA}', 0),
    ('TXB', -5.08), ('RXB', -7.62), ('~{RTSB}', -10.16), ('~{CTSB}', -12.7),
    ('GPIO0/~{DSRB}', -15.24), ('GPIO1/~{DTRB}', -17.78), ('GPIO2/~{CDB}', -20.32), ('GPIO3/~{RIB}', -22.86),
]
SIGNALS_LEFT = [   # between the supply pins: (name, y)
    ('I2C/~{SPI}', 15.24), ('~{CS}/A0', 12.7), ('SI/A1', 10.16), ('SO', 7.62), ('SCL/SCLK', 2.54), ('SDA', 0),
    ('~{IRQ}', -5.08), ('~{RESET}', -7.62), ('XTAL1', -12.7), ('XTAL2', -15.24),
]
VARIANTS = {
    'SC16IS752IPW': dict(
        footprint='nw-cold-silicon:TSSOP28', mpn='SC16IS752IPW,128', top=22.86, bottom=-25.4,
        left=[('VDD', 20.32)] + SIGNALS_LEFT + [('VSS', -22.86)],
        # Figure 2 and Table 2, TSSOP28 column
        numbers={'~{RTSA}': '1', '~{CTSA}': '2', 'TXA': '3', 'RXA': '4', '~{RESET}': '5', 'XTAL1': '6', 'XTAL2': '7',
                 'VDD': ['8'], 'I2C/~{SPI}': '9', '~{CS}/A0': '10', 'SI/A1': '11', 'SO': '12', 'SCL/SCLK': '13',
                 'SDA': '14', '~{IRQ}': '15', '~{CTSB}': '16', '~{RTSB}': '17', 'GPIO0/~{DSRB}': '18',
                 'GPIO1/~{DTRB}': '19', 'GPIO2/~{CDB}': '20', 'GPIO3/~{RIB}': '21', 'VSS': ['22'], 'TXB': '23',
                 'RXB': '24', 'GPIO4/~{DSRA}': '25', 'GPIO5/~{DTRA}': '26', 'GPIO6/~{CDA}': '27', 'GPIO7/~{RIA}': '28'},
        count=28),
    'SC16IS752IBS': dict(
        footprint='nw-cold-silicon:MLF32-5X5', mpn='SC16IS752IBS,128', top=27.94, bottom=-30.48,
        left=[('VDD', 25.4), ('VDD', 22.86), ('VDD', 20.32)] + SIGNALS_LEFT +
             [('VSS', -20.32), ('VSS', -22.86), ('VSS', -25.4), ('VSS', -27.94)],
        # Figure 3 and Table 2, HVQFN32 column; TH is the footprint's center pad
        numbers={'RXA': '1', '~{RESET}': '2', 'XTAL1': '3', 'XTAL2': '4', 'VDD': ['5', '13', '28'], 'I2C/~{SPI}': '6',
                 '~{CS}/A0': '7', 'SI/A1': '8', 'SO': '9', 'SCL/SCLK': '10', 'SDA': '11', 'VSS': ['12', '21', '29', 'TH'],
                 '~{IRQ}': '14', '~{CTSB}': '15', '~{RTSB}': '16', 'GPIO0/~{DSRB}': '17', 'GPIO1/~{DTRB}': '18',
                 'GPIO2/~{CDB}': '19', 'GPIO3/~{RIB}': '20', 'TXB': '22', 'RXB': '23', 'GPIO4/~{DSRA}': '24',
                 'GPIO5/~{DTRA}': '25', 'GPIO6/~{CDA}': '26', 'GPIO7/~{RIA}': '27', '~{RTSA}': '30', '~{CTSA}': '31',
                 'TXA': '32'},
        count=33),
}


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


for NAME, v in VARIANTS.items():
    TOP, BOTTOM = v['top'], v['bottom']
    supply = {k: list(nums) for k, nums in v['numbers'].items() if isinstance(nums, list)}
    used = []
    t = ('(kicad_symbol_lib\n\t(version 20251024)\n\t(generator "kicad_symbol_editor")\n\t(generator_version "10.0")\n'
         '\t(symbol "%s"\n\t\t(exclude_from_sim no)\n\t\t(in_bom yes)\n\t\t(on_board yes)\n\t\t(in_pos_files yes)\n'
         '\t\t(duplicate_pin_numbers_are_jumpers no)\n' % NAME)
    t += prop('Reference', 'U', 0, BOTTOM - 2.54, False, (1.778, 1.5113))
    t += prop('Value', NAME, 0, TOP + 2.54, False, (1.778, 1.5113))
    t += prop('Footprint', v['footprint'], 0, 0, True)
    t += prop('Datasheet', DATASHEET, 0, 0, True)
    t += prop('Description', DESCRIPTION, 0, 0, True)
    t += prop('DIGIKEY', '', 0, 0, True)
    t += prop('MF', 'NXP', 0, 0, True)
    t += prop('MPN', v['mpn'], 0, 0, True)
    t += '\t\t(symbol "%s_1_1"\n' % NAME
    t += ('\t\t\t(rectangle\n\t\t\t\t(start %s %s)\n\t\t\t\t(end %s %s)\n\t\t\t\t(stroke\n\t\t\t\t\t(width 0.254)\n'
          '\t\t\t\t\t(type solid)\n\t\t\t\t)\n\t\t\t\t(fill\n\t\t\t\t\t(type none)\n\t\t\t\t)\n\t\t\t)\n'
          % (n(XL), n(TOP), n(XR), n(BOTTOM)))
    for side, x, angle in ((v['left'], XL - LEN, 0), (RIGHT, XR + LEN, 180)):
        for name, y in side:
            number = supply[name].pop(0) if name in supply else v['numbers'][name]
            used.append(number)
            t += pin(number, name, TYPES[name], x, y, angle)
    t += '\t\t)\n\t\t(embedded_fonts no)\n\t)\n)\n'
    assert len(used) == len(set(used)) == v['count'] and not any(supply.values()), (NAME, sorted(used))
    out = os.path.join(REPO, 'native', NAME + '.kicad_sym')
    open(out, 'w', encoding='utf-8').write(t)
    # KiCad's own serializer has the last word on the form
    r = subprocess.run(['kicad-cli', 'sym', 'upgrade', '--force', out], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    print('wrote', out, '(%d pins)' % len(used))
