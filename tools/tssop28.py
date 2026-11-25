"""Write native/TSSOP28.kicad_mod: a 28-lead TSSOP, body 4.4 mm wide, pitch 0.65 mm (JEDEC MO-153 AE).

The first part to use it is NXP's SC16IS752IPW (I2C-to-UART bridge, Project-Okapi #80), whose package is
NXP's SOT361-1. Data sheet SC16IS752_SC16IS762 Rev. 9.1 (5 February 2025), Figure 37, gives the outline:
D 9.6 to 9.8 mm, E 4.3 to 4.5, HE 6.2 to 6.6, e 0.65, bp 0.19 to 0.30, Lp 0.50 to 0.75, and names
MO-153 as its JEDEC reference. The data sheet draws no land pattern.

The lands, courtyard, fabrication outline and silkscreen are those of KiCad's own footprint
Package_SO:TSSOP-28_4.4x9.7mm_P0.65mm (kicad-footprint-generator, package/gullwing, MO-153 variation AE;
CC-BY-SA 4.0 with the KiCad libraries' exception). This script copies it under the library's name with the
library's text sizes and without its 3D model and generator field, so the land is KiCad's and is not
redrawn by hand.

Run from the repository root, then rerun tools/build.py.
"""
import os, shutil, tempfile
import pcbnew

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOCK = '/usr/share/kicad/footprints/Package_SO.pretty'
SOURCE = 'TSSOP-28_4.4x9.7mm_P0.65mm'
NAME = 'TSSOP28'
TEXT = pcbnew.FromMM(0.51816)      # the library's native text size
THICK = pcbnew.FromMM(0.09144)

io = pcbnew.PCB_IO_KICAD_SEXPR()
fp = io.FootprintLoad(STOCK, SOURCE)
assert fp is not None, 'KiCad footprint %s not found in %s' % (SOURCE, STOCK)
pads = sorted(fp.Pads(), key=lambda p: int(p.GetNumber()))
assert len(pads) == 28
size = pads[0].GetSize(pcbnew.F_Cu)
x1 = pcbnew.ToMM(pads[0].GetPosition().x)
y1 = pcbnew.ToMM(pads[0].GetPosition().y)
pitch = pcbnew.ToMM(pads[1].GetPosition().y - pads[0].GetPosition().y)
land = '%.3f x %.3f mm at x = +/-%.4f mm, pitch %.2f mm' % (pcbnew.ToMM(size.x), pcbnew.ToMM(size.y), abs(x1), pitch)

fp.SetFPID(pcbnew.LIB_ID('', NAME))
fp.SetLibDescription(
    'TSSOP, 28 leads, body 4.4 x 9.7 mm, pitch 0.65 mm (JEDEC MO-153 AE; NXP SOT361-1). Lands %s, '
    'pin 1 at (%.4f, %.3f): those of KiCad Package_SO:%s (kicad-footprint-generator), copied by '
    'tools/tssop28.py. For the NXP SC16IS752IPW (data sheet Rev. 9.1, Figure 37).' % (land, x1, y1, SOURCE))
fp.SetKeywords('TSSOP SO 28')
for f in list(fp.GetFields()):
    if f.GetName() == 'KiLib_Generator':
        fp.Remove(f)
fp.Models().clear()
fp.Reference().SetTextSize(pcbnew.VECTOR2I(TEXT, TEXT)); fp.Reference().SetTextThickness(THICK)
fp.Value().SetText(NAME)
fp.Value().SetTextSize(pcbnew.VECTOR2I(TEXT, TEXT)); fp.Value().SetTextThickness(THICK)

tmp = tempfile.mkdtemp(prefix='nwcs-tssop-')
lib = os.path.join(tmp, 'n.pretty'); os.mkdir(lib)
io.FootprintSave(lib, fp)
out = os.path.join(REPO, 'native', NAME + '.kicad_mod')
shutil.copy(os.path.join(lib, NAME + '.kicad_mod'), out)
shutil.rmtree(tmp)
print('wrote', out)
print('lands:', land, '| pin 1 at (%.4f, %.3f)' % (x1, y1))
