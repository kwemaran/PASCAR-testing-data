"""Rebuild the published CSVs and SVG figures with Python 3."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAYOUTS = [(2, "buck"), (3, "buck"), (6, "boost"), (7, "boost")]
CELLS = 438
# Maxeon Gen 3 Me3 bin, standard test conditions
VMP = (0.616, 0.626)
VOC = (0.724, 0.734)
POWER = (3.72, 3.78)


def write_csv(name, header, rows):
    with (ROOT / "data" / name).open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def chart(name, title, subtitle, elements):
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 320" role="img">
<title>{title}</title><desc>{subtitle}</desc>
<rect width="780" height="320" fill="white"/>
<g fill="#171717" font-family="Arial, sans-serif" font-size="15">
<text x="24" y="33" font-size="22" font-weight="bold">{title}</text>
<text x="24" y="60">{subtitle}</text>
{''.join(elements)}</g></svg>'''
    (ROOT / "charts" / name).write_text(source)


def label(x, y, value):
    return f'<text x="{x}" y="{y}">{value}</text>'


def line(x1, y1, x2, y2, dashed=False):
    dash = ' stroke-dasharray="6 5"' if dashed else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="2"{dash}/>'


def bar_chart(filename, title, subtitle, values, maximum, unit, reference=None):
    width = 475 / maximum
    marks = []
    for index, ((count, topology), value) in enumerate(zip(LAYOUTS, values)):
        y = 91 + 48 * index
        marks.extend([label(24, y + 17, f"{count} {topology}"),
                      f'<rect x="140" y="{y}" width="{value * width:.2f}" height="22" fill="#444"/>',
                      label(151 + value * width, y + 17, f"{value:.1f} {unit}")])
    marks.append(label(140, 299, "0"))
    if reference:
        x = 140 + reference * width
        marks.extend([line(x, 77, x, 265, True), label(x - 55, 286, f"{reference} V full pack")])
    chart(filename, title, subtitle, marks)


def main():
    rows, voltage, power = [], [], []
    for count, topology in LAYOUTS:
        base, extra = divmod(CELLS, count)
        strings = [base + (i < extra) for i in range(count)]
        assert sum(strings) == CELLS
        for index, size in enumerate(strings, 1):
            endpoints = [round(size * x, 3) for limits in (VMP, VOC, POWER) for x in limits]
            rows.append([count, topology, index, size, *endpoints])
        voltage.append(base * sum(VMP) / 2)
        power.append(max(strings) * POWER[1])
    write_csv("strings.csv", ["trackers", "topology", "string", "series_cells", "vmp_low_V",
              "vmp_high_V", "voc_low_V", "voc_high_V", "peak_low_W", "peak_high_W"], rows)
    bar_chart("voltage.svg", "String operating voltage versus full battery voltage",
              "At 25°C and standard sunlight. Bars use the midpoint for the shorter string in each layout.",
              voltage, 150, "V", 84)
    bar_chart("power.svg", "Peak input power one tracker must handle",
              "Upper end of the Me3 bin at standard test conditions, using the largest string.",
              power, 850, "W")
    # Illustrative run: 8 kWh input baseline, constant conversion efficiencies.
    gains = [i / 10 for i in range(41)]
    scenario = [(g, 8 * .98, 8 * (1 + g / 100) * .97) for g in gains]
    write_csv("energy-sensitivity.csv", ["extra_harvest_percent", "two_buck_kWh", "six_boost_kWh"],
              [[g, round(b, 6), round(s, 6)] for g, b, s in scenario])
    x = lambda gain: 100 + 140 * gain
    y = lambda energy: 245 - (energy - 7.76) * 420
    cross = 100 * (.98 / .97 - 1)
    marks = [line(100, 255, 660, 255), line(100, 93, 100, 255),
             line(100, y(7.84), 660, y(7.84), True),
             line(100, y(scenario[0][2]), 660, y(scenario[-1][2])),
             label(430, y(7.84) + 18, "Two buck (98%)"),
             label(470, 101, "Six boost (97%)"),
             label(x(cross) + 5, y(7.84) - 12, "Break-even: +1.03%"),
             label(160, 306, "Extra panel energy recovered by six independent trackers (%)")]
    for tick in range(5):
        marks.append(label(x(tick), 278, tick))
    for tick in (7.76, 7.84, 7.92, 8.00, 8.08):
        marks.append(label(48, y(tick) + 4, tick))
    chart("energy.svg", "Energy delivered to the DC bus (kWh)",
          "Illustrative 8 kWh run. Converter efficiencies are assumptions. Auxiliary loads excluded.", marks)


if __name__ == "__main__":
    main()
