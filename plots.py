"""The paperwork, at hub scale. One document per unit.

The first version of this file drew all four units as the same floor plan with
different things standing on it. That was wrong, and it is worth recording how,
so it does not come back: a 12-bar blues is time, not floor space, so a band
standing on a chord progression taped across the floor is a picture no musician
has ever drawn. It read as music-adjacent and meant nothing: the metaphor doing
overtime.

What is shared is the frame, not the drawing. Every unit is one sheet of
production paperwork: bounded, with the other three stacked above it as ghost
line and a 4px edge along the bottom. Inside that frame each unit is the
document that unit's musicians actually use.

    1 Like a Version      a stage plot, with the input numbers that tie each
                          source to a line on the input list
    2 Blues to Jazz       a chord chart, twelve bars in three systems, slashes
                          and chord symbols, roman numerals underneath because
                          this one is a teaching chart
    3 Sounds of Australia the listening set-up, the equilateral triangle every
                          stereo reference drawing uses
    4 Level Up            a cue sheet, timecode across the top, stems down the
                          side

Two line weights: a 1px hairline for what is drawn and a 4px keyline for what
bounds. Since the shared shell (19 October 2026) every drawing sits on a white
card, so every drawing is ink. DESIGN.md has the rules.
"""

import re

# ---------------------------------------------------------------- the frame

VB_W, VB_H = 1200, 360

# The sheet is 5% in from each side, and --core-inset in site.css is the same
# 5%, so the multicore starts exactly under the sheet's left edge and ends under
# its right one. That alignment is the whole device: the channels have to look
# like they run out of the bottom edge, not like a row of boxes under a picture.
# Change one and you must change the other.
SH_X, SH_Y, SH_W, SH_H = 60, 92, 1080, 250
SH_R = SH_X + SH_W                # 1140
SH_B = SH_Y + SH_H                # 342, the edge the multicore plugs into

# Ink on a white card since the shared shell (19 October 2026). The drawings
# were chalk on the old black floor; the names stay, so CHALK is now the line
# and the lettering, DIM the labels, and INK the knock-out on a filled shape.
# The same treatment small_stage() got. The Two Grounds Rule still holds: the
# ground decides the ink.
CHALK = "#141517"
DIM = "#5D5F63"
INK = "#FFFFFF"
# The ghost line: the other three units. At 34 percent on white it is about
# 2.4:1, the contrast the chalk version was tuned to, and the dash rather than
# the fade is what carries "not live" (a state never rests on contrast alone).
GHOST = "rgba(20,21,23,.34)"

UNIT_SHORT = {1: "Like a Version", 2: "Blues to Jazz",
              3: "Sounds of Australia", 4: "Level Up"}
SHEET_NAME = {1: "STAGE PLOT", 2: "CHART", 3: "LISTENING SET-UP", 4: "CUE SHEET"}


def _ghosts(live_n):
    """The other three units, as the sheets left on the desk under this one.

    Each is a bracket rather than a whole rectangle: the top edge and the two
    side stubs running down to where the live sheet begins. That is what a stack
    of paper looks like from above, and it leaves the live sheet completely
    clear, which a full ghost rectangle does not.

    Stepped by unit distance, so the year is in order: the unit next to this one
    sits closest.
    """
    others = sorted((n for n in (1, 2, 3, 4) if n != live_n),
                    key=lambda n: abs(n - live_n))
    out = []
    for depth, n in enumerate(others, start=1):
        inset, top = 18 * depth, SH_Y - 20 * depth
        x1, x2 = SH_X - inset, SH_R + inset
        out.append(
            f'<path d="M{x1} {SH_Y} L{x1} {top} L{x2} {top} L{x2} {SH_Y}" '
            f'fill="none" stroke="{GHOST}" stroke-width="1" stroke-dasharray="5 5"/>'
            f'<text x="{x1 + 10}" y="{top - 7}" fill="{DIM}" '
            f'font-family="Atkinson Hyperlegible, sans-serif" font-size="12" '
            f'letter-spacing="1.4">{n} {UNIT_SHORT[n]}</text>')
    return "".join(out)


def _sheet(n):
    """The bounded sheet and the 4px edge along the bottom, with the other
    three units stacked behind it. The edge was where the multicore strip
    plugged in on the old hub; the strip retired with the shell, and the edge
    stays as the world's second line weight.

    Production paperwork is labelled with what it is, in a corner. On the shell
    the card's label does that job, so the sheet carries no name of its own.
    """
    return (
        f'{_ghosts(n)}'
        f'<rect x="{SH_X}" y="{SH_Y}" width="{SH_W}" height="{SH_H}" '
        f'fill="none" stroke="{CHALK}" stroke-width="1"/>'
        f'<line x1="{SH_X}" y1="{SH_B}" x2="{SH_R}" y2="{SH_B}" '
        f'stroke="{CHALK}" stroke-width="4"/>'
''
        # The sheet's name was here, in its corner. On the shell the card's own
        # label names it, so the drawing would say it twice (as small_stage found).
        )


def _tag(x, y, num):
    """An input number in a box: how a stage plot ties a source on the drawing
    to a line on the input list."""
    return (f'<rect x="{x}" y="{y}" width="19" height="16" fill="none" '
            f'stroke="{CHALK}" stroke-width="1"/>'
            f'<text x="{x + 9.5}" y="{y + 12}" fill="{CHALK}" '
            f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
            f'text-anchor="middle">{num}</text>')


def _lbl(x, y, text, anchor="middle", size=10):
    return (f'<text x="{x}" y="{y}" fill="{DIM}" font-family="Atkinson Hyperlegible, sans-serif" '
            f'font-size="{size}" text-anchor="{anchor}" letter-spacing="2.2">{text}</text>')


# ------------------------------------------------------------- the four units


def unit1():
    """A stage plot for the five-piece covering a song.

    Drawn the way a plot is drawn: the kit as a kit rather than one circle, amps
    as boxes behind the players who use them, mics as a head on a stand, wedges
    on the edge pointing back, and every source carrying the input number that
    finds it on the list.
    """
    o = [_sheet(1)]
    st = f'fill="none" stroke="{CHALK}" stroke-width="1"'

    # the kit, upstage centre: kick, snare, two toms, hats, two cymbals, throne
    o.append(f'<g {st}>'
             f'<circle cx="600" cy="170" r="21"/>'          # kick
             f'<circle cx="570" cy="142" r="12"/>'          # snare
             f'<circle cx="596" cy="133" r="11"/>'          # rack tom
             f'<circle cx="630" cy="148" r="14"/>'          # floor tom
             f'<circle cx="547" cy="165" r="10"/>'          # hats
             f'<circle cx="560" cy="117" r="13"/>'          # crash
             f'<circle cx="639" cy="120" r="14"/>'          # ride
             f'<path d="M586 198 h28"/></g>')               # throne
    o.append(_lbl(600, 216, "DRUM KIT"))
    o.append(_tag(487, 118, 1) + _tag(487, 140, 2) + _tag(487, 162, 3))

    # backline upstage: bass rig stage left, guitar amp stage right. An amp
    # goes behind the player who uses it; a plot with the guitar cab downstage
    # of the guitarist is a plot nobody could set up from.
    o.append(f'<g {st}><rect x="160" y="128" width="88" height="34"/></g>')
    o.append(_lbl(204, 182, "BASS RIG"))
    o.append(_tag(258, 136, 5))
    o.append(f'<g {st}><rect x="952" y="128" width="88" height="34"/></g>')
    o.append(_lbl(996, 182, "GTR AMP"))
    o.append(_tag(925, 136, 6))

    # keys mid-stage left, on a stand
    o.append(f'<g {st}><rect x="180" y="210" width="126" height="30"/>'
             f'<path d="M204 240 v12 M282 240 v12"/></g>')
    o.append(_lbl(243, 268, "KEYS"))
    o.append(_tag(316, 216, 4))

    # three vocal mics downstage: a head and a stand
    for x, num, lab in [(470, 7, "BASS / VOX"), (700, 8, "LEAD VOX"),
                        (900, 9, "GTR / VOX")]:
        o.append(f'<g {st}><circle cx="{x}" cy="262" r="9"/>'
                 f'<path d="M{x} 271 v13 M{x - 11} 284 h22"/></g>')
        o.append(_lbl(x, 300, lab))
        o.append(_tag(x + 16, 252, num))

    # wedges on the edge, pointing back at the band
    o.append(f'<g {st}><path d="M430 312 L500 312 L486 338 L444 338 Z"/>'
             f'<path d="M700 312 L770 312 L756 338 L714 338 Z"/></g>')
    o.append(_lbl(422, 330, "WEDGE 1", anchor="end", size=9))
    o.append(_lbl(778, 330, "WEDGE 2", anchor="start", size=9))
    return "".join(o)


def unit2():
    """A 12-bar blues chart: three systems of four bars, slashes and chord
    symbols, roman numerals underneath.

    Three by four rather than twelve across, because that is how a blues chart
    is written and it is how you learn to feel where bar 5 and bar 9 arrive. The
    roman numerals are an analysis layer a teacher adds; a working chart would
    not carry them, and this one is a teaching chart.
    """
    chords = ["F7", "F7", "F7", "F7", "B♭7", "B♭7",
              "F7", "F7", "C7", "B♭7", "F7", "F7"]
    romans = ["I", "I", "I", "I", "IV", "IV", "I", "I", "V", "IV", "I", "I"]
    o = [_sheet(2)]
    # A chart is written at reading width and centred on the page, not stretched
    # to the full sheet. Bars this wide stop reading as bars.
    left, right = 200, 1000
    # The heading sits high, where the sheet's corner name used to be, so the
    # larger hub type (TYPE_SCALE) clears the first system's chord symbols.
    o.append(f'<text x="{left}" y="{SH_Y + 26}" fill="{CHALK}" '
             f'font-family="Atkinson Hyperlegible, sans-serif" font-size="16" font-weight="700" '
             f'letter-spacing="1.2">12-bar blues in F</text>')
    o.append(f'<text x="{right}" y="{SH_Y + 26}" fill="{DIM}" '
             f'font-family="Atkinson Hyperlegible, sans-serif" font-size="12" '
             f'text-anchor="end" letter-spacing="1.4">swing &#183; 4/4</text>')

    barw = (right - left) / 4
    for row in range(3):
        y = SH_Y + 80 + row * 64          # the line this system is written on
        o.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" '
                 f'stroke="{CHALK}" stroke-width="1"/>')
        for b in range(4):
            i = row * 4 + b
            bx = left + barw * b
            o.append(f'<line x1="{bx:.1f}" y1="{y - 15}" x2="{bx:.1f}" y2="{y + 15}" '
                     f'stroke="{CHALK}" stroke-width="1"/>')
            o.append(f'<text x="{bx + 10:.1f}" y="{y - 23}" fill="{CHALK}" '
                     f'font-family="Atkinson Hyperlegible, sans-serif" font-size="15" '
                     f'font-weight="700">{chords[i]}</text>')
            o.append(f'<text x="{bx + barw / 2:.1f}" y="{y + 29}" fill="{DIM}" '
                     f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
                     f'text-anchor="middle" letter-spacing="1">{romans[i]}</text>')
            # four beats, written as slashes, which is what a chart puts there
            for s in range(4):
                sx = bx + barw * (s + 1) / 5
                o.append(f'<line x1="{sx - 4:.1f}" y1="{y + 7}" x2="{sx + 4:.1f}" '
                         f'y2="{y - 7}" stroke="{CHALK}" stroke-width="1"/>')
        o.append(f'<line x1="{right:.1f}" y1="{y - 15}" x2="{right:.1f}" y2="{y + 15}" '
                 f'stroke="{CHALK}" stroke-width="1"/>')
        if row == 2:                      # final double bar
            o.append(f'<line x1="{right - 6:.1f}" y1="{y - 15}" x2="{right - 6:.1f}" '
                     f'y2="{y + 15}" stroke="{CHALK}" stroke-width="1"/>')
    return "".join(o)


def unit3():
    """The listening set-up: the equilateral triangle.

    The drawing every stereo reference uses, and the right sheet for a listening
    unit because where you sit decides what you can hear. Both speakers the same
    distance from the seat as they are from each other, toed in, sixty degrees
    at the seat.
    """
    lx, rx, sy = 336, 864, 158            # the speakers
    px, py = 600, 300                     # the listening position
    st = f'fill="none" stroke="{CHALK}" stroke-width="1"'
    o = [_sheet(3)]

    o.append(f'<path d="M{lx} {sy} L{rx} {sy} L{px} {py} Z" {st}/>')
    # equal sides, ticked the way a plan marks them
    for x1, y1, x2, y2 in [(lx, sy, rx, sy), (lx, sy, px, py), (rx, sy, px, py)]:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        o.append(f'<path d="M{mx - 5:.0f} {my - 6:.0f} l10 12" {st}/>')

    # the speakers, each a cabinet rotated to face the seat with its driver on
    # the face. Toe-in is the whole point of the drawing, so it has to be
    # visible that they are aimed rather than merely placed.
    import math
    for x in (lx, rx):
        a = math.degrees(math.atan2(py - sy, px - x))
        o.append(f'<g {st} transform="translate({x},{sy}) rotate({a:.1f})">'
                 f'<rect x="-30" y="-19" width="56" height="38"/>'
                 f'<circle cx="14" cy="0" r="10"/></g>')
    o.append(_lbl(lx - 17, sy - 40, "LEFT"))
    o.append(_lbl(rx + 17, sy - 40, "RIGHT"))

    # the seat, and the sixty degrees at it
    o.append(f'<rect x="{px - 16}" y="{py - 14}" width="32" height="28" fill="{CHALK}"/>')
    o.append(f'<text x="{px}" y="{py + 6}" fill="{INK}" '
             f'font-family="Atkinson Hyperlegible, sans-serif" font-size="14" '
             f'text-anchor="middle">1</text>')
    o.append(f'<path d="M{px - 26} {py - 46} A 52 52 0 0 1 {px + 26} {py - 46}" {st}/>')
    o.append(f'<text x="{px}" y="{py - 54}" fill="{CHALK}" '
             f'font-family="Atkinson Hyperlegible, sans-serif" font-size="13" '
             f'text-anchor="middle">60&#176;</text>')
    o.append(_lbl(px, py + 34, "THE SEAT YOU LISTEN FROM"))
    o.append(_lbl(px, sy - 40, "ALL THREE SIDES THE SAME LENGTH", size=9))
    return "".join(o)


def unit4():
    """A cue sheet: timecode across the top, stems down the side.

    The one unit whose paperwork really is a grid, because what is being laid
    out is time. The four sections are the picture the music has to land on, and
    a bar in a row means that stem is playing there.
    """
    stems = ["DRUMS", "BASS", "PAD", "LEAD"]
    plays = {0: (2, 3), 1: (1, 2, 3), 2: (0, 1, 2), 3: (2,)}
    times = ["0:00", "0:15", "0:30", "0:45", "1:00"]
    gutter, head = 132, 44
    gx, gw = SH_X + gutter, SH_W - gutter
    rowh = (SH_H - head) / len(stems)
    o = [_sheet(4)]

    o.append(f'<line x1="{gx}" y1="{SH_Y}" x2="{gx}" y2="{SH_B}" '
             f'stroke="{CHALK}" stroke-width="1"/>')
    o.append(f'<line x1="{SH_X}" y1="{SH_Y + head}" x2="{SH_R}" y2="{SH_Y + head}" '
             f'stroke="{CHALK}" stroke-width="1"/>')

    for i, t in enumerate(times):
        x = gx + gw * i / 4
        anchor = "start" if i == 0 else "end" if i == 4 else "middle"
        o.append(f'<text x="{x + (4 if i == 0 else -4 if i == 4 else 0):.1f}" '
                 f'y="{SH_Y + 20}" fill="{CHALK}" '
                 f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
                 f'text-anchor="{anchor}">{t}</text>')
        if 0 < i < 4:
            o.append(f'<line x1="{x:.1f}" y1="{SH_Y + 26}" x2="{x:.1f}" y2="{SH_B}" '
                     f'stroke="{CHALK}" stroke-width="1"/>')
    for i, lab in enumerate(["ESTABLISH", "BUILD", "HIT", "FALL"]):
        o.append(_lbl(gx + gw * (i + 0.5) / 4, SH_Y + head - 12, lab, size=9))

    for i, s in enumerate(stems):
        y = SH_Y + head + rowh * i
        if i:
            o.append(f'<line x1="{SH_X}" y1="{y:.1f}" x2="{SH_R}" y2="{y:.1f}" '
                     f'stroke="{CHALK}" stroke-width="1"/>')
        mid = y + rowh / 2
        o.append(_tag(SH_X + 16, mid - 8, i + 1))
        o.append(f'<text x="{SH_X + 46}" y="{mid + 4:.1f}" fill="{DIM}" '
                 f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
                 f'letter-spacing="2.2">{s}</text>')
        for q in plays[i]:
            x = gx + gw * q / 4
            o.append(f'<rect x="{x + 9:.1f}" y="{mid - 5:.1f}" '
                     f'width="{gw / 4 - 18:.1f}" height="10" fill="{CHALK}"/>')
    return "".join(o)


LARGE = {1: unit1, 2: unit2, 3: unit3, 4: unit4}

ALT = {
    1: ("Stage plot for a five-piece band: drum kit upstage centre on inputs 1 "
        "to 3, keys on input 4, bass rig on 5 and guitar amp on 6, and three "
        "vocal mics downstage on inputs 7 to 9, with two monitor wedges on the "
        "front edge. The other three units are stacked behind it as dashed line."),
    2: ("A 12-bar blues chart in F, written as three systems of four bars with "
        "slash marks for the beats: four bars of F7, two of B flat 7, two of "
        "F7, then C7, B flat 7, F7 and F7, with the roman numerals one, four "
        "and five underneath. The other three units are stacked behind it as "
        "dashed line."),
    3: ("The listening set-up drawn as an equilateral triangle: left and right "
        "speakers toed in toward one listening position, all three sides the "
        "same length, sixty degrees at the seat. The other three units are "
        "stacked behind it as dashed line."),
    4: ("A cue sheet: timecode from 0:00 to 1:00 across the top over four "
        "sections, establish, build, hit and fall, and four numbered stems down "
        "the side, drums, bass, pad and lead, with a bar showing where each one "
        "plays. The other three units are stacked behind it as dashed line."),
}


# The lettering was sized for the old hub, where the drawing ran about 1080px
# wide. In a shell card it runs about 890, so 10-unit labels came out near 7px.
# Scaling the type here, once, keeps every drawing's geometry as it was drawn.
TYPE_SCALE = 1.35


def _scale_type(svg):
    # Not used on the blueprint sheets: they are drawn at 900 wide, a card
    # shows them a little larger than the old plate did, and their key letters
    # sit too close to the next line's numerals to take any more size.
    def up(m):
        return f'{m.group(1)}="{float(m.group(2)) * TYPE_SCALE:.3g}"'
    return re.sub(r'(font-size|letter-spacing)="([\d.]+)"', up, svg)


def large(n):
    """The sheet for unit n, at hub scale."""
    return (f'<svg class="plot-large" viewBox="0 0 {VB_W} {VB_H}" '
            f'role="img" aria-label="{ALT[n]}">{_scale_type(LARGE[n]())}</svg>')


# ----------------------------------------------------------- the small plate
# comp D puts a small drawing in the lesson page's spec column and keeps the
# large one for the hub. Same rule about being a real document applies: this is
# the stage plot reduced, not a diagram of circles with instrument names on it.


SMALL_ALT = ("Small stage plot: drum kit upstage centre on inputs 1 to 3, keys "
             "on 4, bass rig on 5 and guitar amp on 6, three vocal mics "
             "downstage on 7 to 9, and two wedges on the front edge.")


def small_stage():
    """The plot, reduced to fit a 240px column and still be read across a room.

    Everything that survives the reduction is load-bearing: the kit still has
    more than one drum in it, the amps are still upstage of their players, and
    every source still carries its input number, because the number is what the
    drawing is for.
    """
    ink, dim = "#141517", "#5D5F63"
    st = f'fill="none" stroke="{ink}" stroke-width="1"'
    n = (f'<g fill="{ink}" font-family="Atkinson Hyperlegible, sans-serif" font-size="8" '
         f'text-anchor="middle">')
    o = [f'<rect x="8" y="8" width="204" height="118" {st}/>',
         f'<line x1="8" y1="126" x2="212" y2="126" stroke="{ink}" stroke-width="2"/>']
    # the kit
    o.append(f'<g {st}><circle cx="110" cy="44" r="11"/><circle cx="95" cy="30" r="6"/>'
             f'<circle cx="109" cy="26" r="6"/><circle cx="126" cy="33" r="7"/>'
             f'<circle cx="88" cy="42" r="5"/></g>')
    o.append(f'{n}<text x="110" y="47">1</text></g>')
    # backline, upstage of its players
    o.append(f'<g {st}><rect x="26" y="24" width="30" height="14"/>'
             f'<rect x="164" y="24" width="30" height="14"/></g>')
    o.append(f'{n}<text x="41" y="34">5</text><text x="179" y="34">6</text></g>')
    # keys
    o.append(f'<g {st}><rect x="26" y="62" width="40" height="12"/></g>')
    o.append(f'{n}<text x="46" y="71">4</text></g>')
    # three mics on stands
    for x, num in [(104, 7), (140, 8), (176, 9)]:
        o.append(f'<g {st}><circle cx="{x}" cy="88" r="5"/><path d="M{x} 93 v7"/></g>')
        o.append(f'{n}<text x="{x}" y="{108}">{num}</text></g>')
    # wedges on the edge
    o.append(f'<g {st}><path d="M84 112 h26 l-5 12 h-16 Z"/>'
             f'<path d="M150 112 h26 l-5 12 h-16 Z"/></g>')
    # One label, on the left where the floor is empty. The drawing carried
    # "STAGE PLOT" in its own corner as well as in the heading above it, and
    # "DOWNSTAGE EDGE" ran straight through the right-hand wedge at this size.
    o.append(f'<g fill="{dim}" font-family="Atkinson Hyperlegible, sans-serif" font-size="7" '
             f'letter-spacing="1.1"><text x="14" y="121">DOWNSTAGE</text></g>')
    return (f'<svg viewBox="0 0 220 134" width="100%" role="img" '
            f'aria-label="{SMALL_ALT}">{"".join(o)}</svg>')


# ----------------------------------------------------------- the blueprint
# Four sheets of Term 2's own paperwork, not a fifth and sixth unit plan.
# Same corner-labelled, bounded-sheet convention as the four units above
# (production paperwork names itself), but with no ghost brackets and no
# downstage edge: a blueprint sheet is not one of the four rooms and nothing
# plugs into it from below. What is shared with the units is the habit of
# labelling a document in its own corner, not the frame itself.

BPW, BPH = 900, 300
BPW2, BPH2 = 900, 210

# Ink on sheet. These were always ink, because a blueprint sheet sat on the
# light plate rather than the old black floor; since the shell everything sits
# on a white card, so every drawing in this file is ink now.
BP_INK, BP_DIM = "#141517", "#5D5F63"


def _bpframe(w, h, name):
    # The name used to sit in the corner. On the shell the page's head card
    # names the sheet, so the frame carries none (name is kept for the callers).
    return (f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" '
            f'stroke="{BP_INK}" stroke-width="1"/>')


def _bphead(left, right, title, note):
    return (f'<text x="{left}" y="52" fill="{BP_INK}" font-family="Atkinson Hyperlegible, sans-serif" '
            f'font-size="15" font-weight="700" letter-spacing="1.2">{title}</text>'
            f'<text x="{right}" y="52" fill="{BP_DIM}" font-family="Atkinson Hyperlegible, sans-serif" '
            f'font-size="11" text-anchor="end" letter-spacing="1.4">{note}</text>')


def _bptag(x, y, num):
    return (f'<rect x="{x}" y="{y}" width="19" height="16" fill="none" '
            f'stroke="{BP_INK}" stroke-width="1"/>'
            f'<text x="{x + 9.5}" y="{y + 12}" fill="{BP_INK}" '
            f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
            f'text-anchor="middle">{num}</text>')


def _bplbl(x, y, text, anchor="middle", size=10):
    return (f'<text x="{x}" y="{y}" fill="{BP_DIM}" font-family="Atkinson Hyperlegible, sans-serif" '
            f'font-size="{size}" text-anchor="{anchor}" letter-spacing="2.2">{text}</text>')


def bp_progression():
    """The 12-bar frame in roman numerals, the movable half of the pair unit2's
    hub chart already draws concretely. That chart is one performance of this
    blueprint, in F; this is the numbers under it that do not change when the
    key does, which is the whole point of lesson 4."""
    left, right = 60, 840
    romans = ["I", "I", "I", "I", "IV", "IV", "I", "I", "V", "IV", "I", "I"]
    fkeys = ["F7", "F7", "F7", "F7", "B♭7", "B♭7",
             "F7", "F7", "C7", "B♭7", "F7", "F7"]
    o = [_bpframe(BPW, BPH, "PROGRESSION"),
         _bphead(left, right, "12-bar blues, I–IV–V", "movable: same numbers, any key")]
    barw = (right - left) / 4
    for row in range(3):
        # 74 apart, with the key letter tucked under its own line, so it never
        # touches the numeral above the next line (it did once in Atkinson).
        y = 96 + row * 74
        o.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
        for b in range(4):
            i = row * 4 + b
            bx = left + barw * b
            o.append(f'<line x1="{bx:.1f}" y1="{y - 16}" x2="{bx:.1f}" y2="{y + 16}" '
                     f'stroke="{BP_INK}" stroke-width="1"/>')
            o.append(f'<text x="{bx + barw / 2:.1f}" y="{y - 24}" fill="{BP_INK}" '
                     f'font-family="Atkinson Hyperlegible, sans-serif" font-size="18" font-weight="700" '
                     f'text-anchor="middle">{romans[i]}</text>')
            o.append(f'<text x="{bx + barw / 2:.1f}" y="{y + 27}" fill="{BP_DIM}" '
                     f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
                     f'text-anchor="middle" letter-spacing="1">{fkeys[i]}</text>')
        o.append(f'<line x1="{right}" y1="{y - 16}" x2="{right}" y2="{y + 16}" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
        if row == 2:
            o.append(f'<line x1="{right - 6}" y1="{y - 16}" x2="{right - 6}" y2="{y + 16}" '
                     f'stroke="{BP_INK}" stroke-width="1"/>')
    return "".join(o)


VOICINGS = [
    ("I7", "F7", [("1", "F"), ("3", "A"), ("5", "C"), ("♭7", "E♭")]),
    ("IV7", "B♭7", [("1", "B♭"), ("3", "D"), ("5", "F"), ("♭7", "A♭")]),
    ("V7", "C7", [("1", "C"), ("3", "E"), ("5", "G"), ("♭7", "B♭")]),
]


def bp_voicings():
    """Three four-note stacks, root to flattened seventh, one per chord the
    progression names. A note is a filled dot rather than a real key or a real
    notehead, the same abstraction unit1's kit and mics already use: the
    interval order is what carries the shape, not a claim about how a piano
    key actually looks."""
    o = [_bpframe(BPW, BPH, "VOICINGS"),
         _bphead(60, 840, "Dominant 7th, root to ♭7",
                 "movable: 1, 3, 5, ♭7 in any key")]
    cxs = [220, 470, 720]
    base_y, step = 250, 42
    for cx, (roman, chord, notes) in zip(cxs, VOICINGS):
        o.append(f'<text x="{cx}" y="86" fill="{BP_INK}" font-family="Atkinson Hyperlegible, sans-serif" '
                 f'font-size="16" font-weight="700" text-anchor="middle">{roman}'
                 f'<tspan fill="{BP_DIM}" font-size="12" dx="6">{chord}</tspan></text>')
        top_y = base_y - (len(notes) - 1) * step
        o.append(f'<line x1="{cx}" y1="{base_y}" x2="{cx}" y2="{top_y}" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
        for i, (deg, name) in enumerate(notes):
            y = base_y - i * step
            o.append(f'<circle cx="{cx}" cy="{y}" r="5" fill="{BP_INK}"/>')
            o.append(_bptag(cx - 78, y - 8, deg))
            o.append(f'<text x="{cx + 16}" y="{y + 4}" fill="{BP_INK}" '
                     f'font-family="Atkinson Hyperlegible, sans-serif" font-size="12">{name}</text>')
    return "".join(o)


def bp_drum_pattern():
    """One bar of swing: the ride's long-short cell twice over, the hi-hat
    closing on 2 and 4, the snare backbeat sitting with it. Written on the same
    triplet-eighth grid a jazz chart uses, twelve units to the bar, three to
    the beat, because that is the grid the swung "and" actually falls on."""
    left, right = 200, 840
    top, rowh = 88, 62
    gw = right - left
    colw = gw / 12
    rows = [("RIDE", [0, 2, 3, 6, 8, 9]), ("SNARE", [3, 9]), ("HI-HAT", [3, 9])]
    o = [_bpframe(BPW, BPH, "DRUM PATTERN"),
         _bphead(left, right, "Swing feel, one bar", "ride · backbeat · hi-hat on 2 & 4")]
    for c in range(0, 13, 3):
        x = left + colw * c
        o.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{top + 3 * rowh}" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
    for beat in range(4):
        x = left + colw * (beat * 3 + 1.5)
        o.append(_bplbl(x, top - 12, str(beat + 1), size=10))
    for ri, (label, hits) in enumerate(rows):
        y = top + ri * rowh
        if ri:
            o.append(f'<line x1="{left - 130}" y1="{y}" x2="{right}" y2="{y}" '
                     f'stroke="{BP_INK}" stroke-width="1"/>')
        mid = y + rowh / 2
        # Clear of the left rule, which stands at left - 150.
        o.append(f'<text x="{left - 140}" y="{mid + 4:.1f}" fill="{BP_DIM}" '
                 f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11" '
                 f'letter-spacing="2.2">{label}</text>')
        for c in hits:
            x = left + colw * (c + 0.5)
            if ri == 0:
                o.append(f'<path d="M{x - 6:.1f} {mid - 6:.1f} L{x + 6:.1f} {mid + 6:.1f} '
                         f'M{x - 6:.1f} {mid + 6:.1f} L{x + 6:.1f} {mid - 6:.1f}" '
                         f'stroke="{BP_INK}" stroke-width="1"/>')
            else:
                o.append(f'<rect x="{x - 9:.1f}" y="{mid - 5:.1f}" width="18" height="10" '
                         f'fill="{BP_INK}"/>')
    o.append(f'<line x1="{left - 150}" y1="{top}" x2="{left - 150}" y2="{top + 3 * rowh}" '
             f'stroke="{BP_INK}" stroke-width="1"/>')
    return "".join(o)


def bp_walking_bass():
    """The two rules, shown once: root on the change, approach by step or by
    semitone. F7 to B♭7 is bar 4 into bar 5 of the progression above, the
    first change in the form, so the excerpt is the change a student meets
    first rather than an invented one."""
    left, right = 80, 820
    notes = [("F", "root"), ("A", ""), ("C", ""), ("A", "approach"),
             ("B♭", "root"), ("D", ""), ("F", ""), ("D", "")]
    o = [_bpframe(BPW2, BPH2, "WALKING BASS"),
         _bphead(left, right, "F7 to B♭7, the first change in the form",
                 "root · step or semitone · root")]
    y = 130
    barmid = (left + right) / 2
    o.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" '
             f'stroke="{BP_INK}" stroke-width="1"/>')
    o.append(f'<line x1="{left}" y1="{y - 18}" x2="{left}" y2="{y + 18}" '
             f'stroke="{BP_INK}" stroke-width="1"/>')
    o.append(f'<line x1="{barmid}" y1="{y - 18}" x2="{barmid}" y2="{y + 18}" '
             f'stroke="{BP_INK}" stroke-width="1"/>')
    o.append(f'<line x1="{right}" y1="{y - 18}" x2="{right}" y2="{y + 18}" '
             f'stroke="{BP_INK}" stroke-width="1"/>')
    o.append(f'<text x="{left + 4}" y="{y - 26}" fill="{BP_DIM}" '
             f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11">F7</text>')
    o.append(f'<text x="{barmid + 4}" y="{y - 26}" fill="{BP_DIM}" '
             f'font-family="Atkinson Hyperlegible, sans-serif" font-size="11">B♭7</text>')
    step = (right - left) / 8
    for i, (name, tag) in enumerate(notes):
        x = left + step * (i + 0.5)
        o.append(f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{BP_INK}"/>')
        o.append(f'<text x="{x:.1f}" y="{y + 30}" fill="{BP_INK}" '
                 f'font-family="Atkinson Hyperlegible, sans-serif" font-size="12" '
                 f'text-anchor="middle">{name}</text>')
        if tag:
            o.append(_bplbl(x, y - 34, tag, size=9))
    return "".join(o)



# ------------------------------------------------- Term 1's three sheets
# Room paperwork rather than chart paperwork: the cards a player holds, the
# routine on the wall and the set-up map. Same frame, ink and lettering as the
# Term 2 sheets.

BPW3, BPH3 = 900, 430
BPW4, BPH4 = 900, 250
BPW5, BPH5 = 900, 370


def _bptext(x, y, text, size=12, bold=False, fill=None, anchor="start"):
    w = ' font-weight="700"' if bold else ""
    return (f'<text x="{x}" y="{y}" fill="{fill or BP_INK}" '
            f'font-family="Atkinson Hyperlegible, sans-serif" font-size="{size}"{w} '
            f'text-anchor="{anchor}">{text}</text>')


ROLE_CARDS = [
    ("MELODY", ["Voices, and keys", "right hand"],
     ["E, D, C, C", "one long note a bar", "sung on “oo”"],
     ["The harmony, so you", "stay in tune"]),
    ("HARMONY", ["Guitars and keys"],
     ["C, G, Am, F", "four strums a bar", "guitar F: play Fmaj7"],
     ["The bass, for the", "chord change"]),
    ("BASS", ["Bass guitar, and keys", "left hand"],
     ["C, G, A, F", "the root note on", "every beat"],
     ["The kick drum"]),
    ("GROOVE", ["Drums, shakers and", "body percussion"],
     ["Kick on 1 and 3", "snare on 2 and 4", "hi-hat: eight a bar"],
     ["The bass, so you", "lock together"]),
]


def bp_role_cards():
    """The loop across the top, then one card per role. The loop is drawn
    once, above all four, because the whole room is playing the same four
    bars and the cards only differ in what each role does with them."""
    left, right = 60, 840
    o = [_bpframe(BPW3, BPH3, "ROLE CARDS"),
         _bphead(left, right, "One loop in C, four roles", "4/4 · one chord a bar · about 80 bpm")]
    y = 104
    barw = (right - left) / 4
    o.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" stroke="{BP_INK}" stroke-width="1"/>')
    for i, (ch, rn) in enumerate([("C", "I"), ("G", "V"), ("Am", "vi"), ("F", "IV")]):
        bx = left + barw * i
        o.append(f'<line x1="{bx:.1f}" y1="{y - 16}" x2="{bx:.1f}" y2="{y + 16}" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
        o.append(_bptext(bx + barw / 2, y - 22, ch, size=18, bold=True, anchor="middle"))
        o.append(_bptext(bx + barw / 2, y + 30, rn, size=11, fill=BP_DIM, anchor="middle"))
    # a repeat sign at the end: the loop goes round
    o.append(f'<line x1="{right - 6}" y1="{y - 16}" x2="{right - 6}" y2="{y + 16}" '
             f'stroke="{BP_INK}" stroke-width="1"/>'
             f'<line x1="{right}" y1="{y - 16}" x2="{right}" y2="{y + 16}" '
             f'stroke="{BP_INK}" stroke-width="3"/>'
             f'<circle cx="{right - 14}" cy="{y - 6}" r="2.2" fill="{BP_INK}"/>'
             f'<circle cx="{right - 14}" cy="{y + 6}" r="2.2" fill="{BP_INK}"/>')
    top, h, w, gap = 160, 246, 180, 20
    for k, (role, who, play, listen) in enumerate(ROLE_CARDS):
        x = left + k * (w + gap)
        o.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="none" '
                 f'stroke="{BP_INK}" stroke-width="1"/>'
                 f'<line x1="{x}" y1="{top + h}" x2="{x + w}" y2="{top + h}" '
                 f'stroke="{BP_INK}" stroke-width="4"/>')
        o.append(_bptext(x + 14, top + 28, role, size=14, bold=True))
        yy = top + 56
        for label, lines in (("WHO", who), ("PLAY", play), ("LISTEN TO", listen)):
            o.append(_bplbl(x + 14, yy, label, anchor="start", size=9))
            for ln in lines:
                yy += 17
                o.append(_bptext(x + 14, yy, ln, size=12))
            yy += 26
    return "".join(o)


WARM_UP = [
    ("0:00", "STAND", ["Feet apart", "knees soft", "shoulders down"]),
    ("0:30", "BREATHE", ["In for 4", "hiss out for 8", "three times"]),
    ("1:30", "SIREN", ["Lip trill or “ng”", "low to high", "and back down"]),
    ("2:30", "SING", ["Hum 5 4 3 2 1", "then sing “mah”", "start a bit higher"]),
    ("3:30", "HANDS", ["Shake out", "stretch fingers", "circle wrists"]),
    ("4:00", "PLAY", ["Your part slowly", "then at tempo"]),
]


def bp_warm_up():
    """Six steps on a five-minute ruler. Voice first, then hands, then the
    instrument, so a player never picks up cold."""
    left, right = 60, 840
    o = [_bpframe(BPW4, BPH4, "WARM-UP"),
         _bphead(left, right, "Warm-up, voice then hands", "five minutes · every lesson · no one leads it")]
    n = len(WARM_UP)
    colw = (right - left) / n
    y = 92
    o.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" stroke="{BP_INK}" stroke-width="1"/>')
    for i, (t, name, lines) in enumerate(WARM_UP):
        x = left + colw * i
        o.append(f'<line x1="{x:.1f}" y1="{y - 6}" x2="{x:.1f}" y2="{y + 6}" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
        o.append(_bptext(x + 4, y - 10, t, size=10, fill=BP_DIM))
        bx, bw = x + 6, colw - 12
        o.append(f'<rect x="{bx:.1f}" y="{y + 20}" width="{bw:.1f}" height="118" fill="none" '
                 f'stroke="{BP_INK}" stroke-width="1"/>')
        o.append(_bptag(bx + 8, y + 30, i + 1))
        o.append(_bptext(bx + 34, y + 43, name, size=12, bold=True))
        for j, ln in enumerate(lines):
            o.append(_bptext(bx + 8, y + 72 + j * 18, ln, size=11))
    o.append(f'<line x1="{right}" y1="{y - 6}" x2="{right}" y2="{y + 6}" '
             f'stroke="{BP_INK}" stroke-width="1"/>')
    o.append(_bptext(right - 4, y - 10, "5:00", size=10, fill=BP_DIM, anchor="end"))
    return "".join(o)


SET_UP = ["Amps and PA in, off, at zero", "Cables along the back wall",
          "Instruments out, cases to rack", "Plug in, switch on, volume up",
          "Tune", "Mics on stands, PA up last"]
PACK_DOWN = ["PA and amp volumes to zero", "Switch off, then unplug",
             "Coil cables over-under", "Instruments back in the rack",
             "Stands folded, mics away", "Chairs back, power boards off"]


def bp_set_up():
    """The band corner as a plan, with the set-up order beside it and the
    pack-down order under that. The plan shows where things go relative to
    each other, not one room's walls: the stage plot's positions, the cable
    run along the back and a walkway nothing crosses."""
    o = [_bpframe(BPW5, BPH5, "SET-UP"),
         _bphead(60, 840, "Set-up and pack-down", "the same order every lesson")]
    st = f'fill="none" stroke="{BP_INK}" stroke-width="1"'
    rx, ry, rw, rh = 60, 78, 470, 270
    o.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" {st}/>')
    # back wall: power boards and the cable run, dashed
    o.append(f'<line x1="{rx}" y1="{ry}" x2="{rx + rw}" y2="{ry}" stroke="{BP_INK}" stroke-width="4"/>')
    for px in (150, 300, 450):
        o.append(f'<rect x="{px}" y="{ry + 6}" width="26" height="9" fill="{BP_INK}"/>')
    o.append(f'<path d="M{rx + 74} {ry + 24} H{rx + rw - 20}" stroke="{BP_INK}" '
             f'stroke-width="1" stroke-dasharray="5 4" fill="none"/>')
    o.append(_bplbl(rx + rw - 22, ry + 38, "CABLE RUN", anchor="end", size=9))
    o.append(_bptag(rx + rw - 18, ry + 15, 2))
    # the rack and cases, against the side wall
    o.append(f'<rect x="{rx + 6}" y="{ry + 20}" width="52" height="150" {st}/>')
    for gy in range(ry + 34, ry + 166, 16):
        o.append(f'<line x1="{rx + 14}" y1="{gy}" x2="{rx + 50}" y2="{gy}" stroke="{BP_INK}" stroke-width="1"/>')
    o.append(_bplbl(rx + 32, ry + 188, "RACK", size=9))
    o.append(_bptag(rx + 22, ry + 196, 3))
    # backline and kit, stage plot positions
    o.append(f'<g {st}><rect x="{rx + 80}" y="{ry + 44}" width="56" height="22"/>'
             f'<rect x="{rx + 380}" y="{ry + 44}" width="56" height="22"/></g>')
    o.append(_bplbl(rx + 108, ry + 82, "BASS AMP", size=9))
    o.append(_bplbl(rx + 408, ry + 82, "GTR AMP", size=9))
    o.append(_bptag(rx + 140, ry + 47, 1))
    o.append(f'<g {st}><circle cx="{rx + 250}" cy="{ry + 74}" r="16"/>'
             f'<circle cx="{rx + 228}" cy="{ry + 56}" r="9"/>'
             f'<circle cx="{rx + 252}" cy="{ry + 48}" r="8"/>'
             f'<circle cx="{rx + 276}" cy="{ry + 62}" r="10"/></g>')
    o.append(_bplbl(rx + 250, ry + 108, "DRUMS", size=9))
    o.append(f'<g {st}><rect x="{rx + 86}" y="{ry + 104}" width="84" height="20"/></g>')
    o.append(_bplbl(rx + 128, ry + 140, "KEYS", size=9))
    # mics downstage and the PA either side, facing the seats
    for mx in (rx + 190, rx + 250, rx + 310):
        o.append(f'<g {st}><circle cx="{mx}" cy="{ry + 152}" r="6"/>'
                 f'<path d="M{mx} {ry + 158} v10 M{mx - 8} {ry + 168} h16"/></g>')
    o.append(_bplbl(rx + 250, ry + 186, "MICS", size=9))
    o.append(_bptag(rx + 322, ry + 143, 6))
    for sx in (rx + 76, rx + 418):
        o.append(f'<rect x="{sx}" y="{ry + 150}" width="26" height="22" {st}/>')
    o.append(_bplbl(rx + 444, ry + 190, "PA", size=9, anchor="end"))
    o.append(_bptag(rx + 448, ry + 152, 1))
    # the walkway nothing crosses, then the seats
    o.append(f'<rect x="{rx + 66}" y="{ry + 200}" width="{rw - 72}" height="22" fill="none" '
             f'stroke="{BP_INK}" stroke-width="1" stroke-dasharray="3 3"/>')
    o.append(_bplbl(rx + 66 + (rw - 72) / 2, ry + 215, "WALKWAY · KEEP CLEAR", size=9))
    for i in range(9):
        o.append(f'<rect x="{rx + 90 + i * 40}" y="{ry + 236}" width="22" height="16" {st}/>')
    o.append(_bplbl(rx + 66 + (rw - 72) / 2, ry + 266, "SEATS", size=9))
    # the two orders
    lx = 570
    o.append(_bplbl(lx, 96, "SET UP", anchor="start", size=10))
    o.append(_bplbl(lx, 244, "PACK DOWN", anchor="start", size=10))
    for top, items in ((104, SET_UP), (252, PACK_DOWN)):
        for i, item in enumerate(items):
            yy = top + i * 19 + 12
            o.append(_bptext(lx, yy, str(i + 1), size=11, bold=True))
            o.append(_bptext(lx + 18, yy, item, size=11))
    return "".join(o)


BP_DRAW = {
    "12-bar-progression": (bp_progression, BPW, BPH),
    "piano-voicings": (bp_voicings, BPW, BPH),
    "drum-pattern": (bp_drum_pattern, BPW, BPH),
    "walking-bass-rules": (bp_walking_bass, BPW2, BPH2),
    "role-cards": (bp_role_cards, BPW3, BPH3),
    "warm-up-card": (bp_warm_up, BPW4, BPH4),
    "set-up-and-pack-down": (bp_set_up, BPW5, BPH5),
}

BP_ALT = {
    "12-bar-progression": ("The 12-bar blues frame in roman numerals, three "
        "systems of four bars: I for four bars, IV for two, I for two, then V, "
        "IV, I and I, with the F-key chord names written small underneath each "
        "numeral."),
    "piano-voicings": ("Three four-note dominant 7th voicings, root to "
        "flattened seventh, for I7, IV7 and V7: F7 spelled F, A, C, E flat; "
        "B flat 7 spelled B flat, D, F, A flat; C7 spelled C, E, G, B flat."),
    "drum-pattern": ("One bar of swing feel on a twelve-unit triplet grid: the "
        "ride pattern hitting a long-short cell twice, the snare backbeat on "
        "beats 2 and 4, and the hi-hat closing with it on 2 and 4."),
    "walking-bass-rules": ("An eight-note walking bass line over the "
        "progression's first chord change, F7 to B flat 7: F, A, C, A into B "
        "flat, D, F, D, landing on the root at the change and approaching it "
        "by semitone the note before."),
    "role-cards": ("The class loop in C, one chord a bar: C, G, A minor and F, "
        "numbered I, V, vi and IV, with a repeat sign. Under it four role cards. "
        "Melody: voices and keys right hand, sing E, D, C, C on oo, one long note a "
        "bar, listen to the harmony. Harmony: guitars and keys, C, G, A minor, F, "
        "four strums a bar, guitar plays F major 7, listen to the bass. Bass: bass "
        "guitar and keys left hand, roots C, G, A, F on every beat, listen to the kick "
        "drum. Groove: drums, shakers and body percussion, kick on 1 and 3, snare on "
        "2 and 4, eight hi-hats a bar, listen to the bass."),
    "warm-up-card": ("A five-minute warm-up in six steps: stand with feet apart, "
        "knees soft and shoulders down; breathe in for 4 and hiss out for 8, three "
        "times; lip trill or ng siren low to high and back; hum 5 4 3 2 1 then sing "
        "mah, starting a bit higher each time; shake out hands, stretch fingers and "
        "circle wrists; play your part slowly, then at tempo."),
    "set-up-and-pack-down": ("A plan of the band corner: power boards and a cable "
        "run along the back wall, the rack on the side wall, bass amp, drums and "
        "guitar amp across the back, keys at the side, three mics at the front with "
        "a PA speaker either side, then a walkway to keep clear and the seats. Set "
        "up: amps and PA in place, off and at zero; cables along the back wall; "
        "instruments out and cases to the rack; plug in, switch on, then volume up; "
        "tune; mics on stands and PA up last. Pack down: PA and amp volumes to zero; "
        "switch off, then unplug; coil cables over-under; instruments back in the "
        "rack; stands folded and mics away; chairs back and power boards off."),
}


def blueprint(slug):
    """The sheet for blueprint item `slug`, at plate scale."""
    draw, w, h = BP_DRAW[slug]
    return (f'<svg class="plot-bp" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{BP_ALT[slug]}">{draw()}</svg>')
