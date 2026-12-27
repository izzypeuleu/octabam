"""ismael-midiverb -- octabam, with MIDIVERB (Alesis Midiverb / Midiverb II / Midifex) on FX2.

MIDIVERB is repeat98's Modwerk module, ported here: an FX2 effect with 4 knobs
(PROG, LEVL, BANK, MIX) that runs the originals' programs at their own 16-bit
arithmetic. Everything else is octabam's composition.
"""

from remix.schema import Pin, Remix
from remix.official import CORE, COLDFIRE

STOCK12 = ("FILTER", "EQUALIZER", "DJ EQ", "PHASER", "FLANGER", "CHORUS", "SPATIALIZER",
           "COMB FILTER", "SIDECHAIN_COMPRESSOR", "LO-FI", "DELAY", "PLATE REV")
OURS = ("MODULATION", "SPECTRUM", "CHARACTER", "SHATTER")
STOCK_FX1 = ("FILTER", "EQUALIZER", "DJ EQ", "PHASER", "FLANGER", "CHORUS", "SPATIALIZER",
             "COMB FILTER", "SIDECHAIN_COMPRESSOR", "LO-FI")

REMIX = Remix(
    name="ismael-midiverb",
    image_name="MIDIVERB",
    family="effects",
    doc="octabam with MIDIVERB (Alesis Midiverb I/II/Midifex) added on FX2.",
    modules=CORE + ("LOFI AMF FIX", "MODE DEFAULTS", "DLPUMP", "DLCOPY", "SC LOAD METER BRIDGE",
                    "KEYBUS", "SC KEYBUS BRIDGE")
            + STOCK12 + OURS
            + COLDFIRE
            + ("MIDIVERB",),
    window=(("DLCOPY", 0x33DCB), ("KEYBUS", 0x37EA0), ("LOAD METER", 0x37DA3), ("FRAME RECOVERY", 0x37E60),
            ("SPECTRUM", 0x33820), ("CHARACTER", 0x3B820), ("MODULATION", 0x37820),
            ("SIDECHAIN_COMPRESSOR", 0x3F820), ("SHATTER", 0x33820)),
    window_demand=("MODULATION", "SPECTRUM", "CHARACTER", "SIDECHAIN_COMPRESSOR", "SHATTER"),
    window_homes=(("MODULATION", 0x33820), ("MODULATION", 0x3B820), ("MODULATION", 0x3F820),
                  ("SPECTRUM", 0x37820), ("SPECTRUM", 0x3B820), ("SPECTRUM", 0x3F820),
                  ("CHARACTER", 0x33820), ("CHARACTER", 0x37820), ("CHARACTER", 0x3F820),
                  ("SHATTER", 0x37820), ("SHATTER", 0x3BDA3), ("SHATTER", 0x3F820)),
    window_guard=("PLATE REV",),
    window_loader=0x33E70,
    fx1=STOCK_FX1 + ("SPECTRUM", "CHARACTER", "MODULATION"),
    fx2=STOCK_FX1 + ("SPECTRUM", "CHARACTER", "MODULATION",
                     "DELAY", "PLATE REV", "SHATTER", "MIDIVERB"),
    name_tag=False,
    fallback="NONE",
    settings={("octabam.usb", "TRACKS"): "PRE", ("octabam.usb", "MAIN"): 1,
              ("octabam.usb", "CUE"): 1, ("octabam.usb", "MASTER"): 0,
              ("octabam.usb", "IN"): "OFF",
              ("kyoti.mute-modes", "PLACE"): Pin("DRAM"),
              ("octabam.sidechain-compressor", "FORM"): Pin("SHARED"),
              ("octabam.sidechain-compressor", "PLACE"): Pin("DRAM"),
              ("ilia.cxosc", "PLACE"): Pin("DRAM"),
              **{(f"octabam.{k.lower()}", "SLOTS"): Pin("FX1+FX2")
                 for k in ("SPECTRUM", "CHARACTER", "MODULATION")}},
)
