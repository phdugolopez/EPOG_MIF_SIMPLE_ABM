"""The reports of docs/results/ as PDF, through pandoc and xelatex.

    python3 docs/results/scripts/build_pdf.py

Each v4-results-*.md gives a PDF beside it. The widths of the columns of every table are
set from the length of its cells, since pandoc gives equal widths to the columns of a pipe
table whose lines are long. The full reports are set in 10 pt with margins of 2 cm; the
short ones in 11 pt with margins of 2.5 cm, the layout their size is stated for. Figures are
kept in place in both: a floating figure next to a long table can run off the page.
"""
import pathlib
import re
import subprocess
import tempfile

FOLDER = pathlib.Path(__file__).resolve().parents[1]
HEADER = r"""
\usepackage{float}
\floatplacement{figure}{FIGURES}
\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\TABLESIZE}
\usepackage{caption}
\captionsetup{font=small,labelformat=empty,skip=4pt}
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
"""
# The budget is the number of characters of a table row that fit in the text width.
LAYOUTS = {
    "full": {"fontsize": "10pt", "margin": "2cm", "table": r"\footnotesize",
             "figures": "H", "budget": 96},
    "short": {"fontsize": "11pt", "margin": "2.5cm", "table": r"\footnotesize",
              "figures": "H", "budget": 80},
}
SHORT_CELL = 24       # a column whose longest cell is at most this long is not wrapped
MIN_WRAPPED = 14      # the least width of a column that wraps
PADDING = 3           # the space between two columns, in characters


def plain(cell: str) -> str:
    """A cell without its markup, to measure it."""
    return re.sub(r"[`*]", "", cell).strip()


def column_widths(cells: list[list[str]], budget: int) -> list[int]:
    """The relative width of each column, in characters. A column whose longest cell is
    short keeps that length, so that it stays on one line; when the table is wider than
    the budget the columns of long text share what is left and wrap."""
    count = len(cells[0])
    natural = []
    words = []
    for column in range(count):
        texts = [row[column] for row in cells if column < len(row)]
        natural.append(max(len(text) for text in texts))
        words.append(max((len(word) for text in texts for word in text.split()), default=0))
    if sum(natural) <= budget:
        return [width + PADDING for width in natural]
    short = [width <= SHORT_CELL for width in natural]
    room = budget - sum(width for width, keep in zip(natural, short) if keep)
    long_total = sum(width for width, keep in zip(natural, short) if not keep)
    widths = []
    for column in range(count):
        if short[column]:
            widths.append(natural[column] + PADDING)
        else:
            share = room * natural[column] / long_total
            widths.append(int(max(words[column], MIN_WRAPPED, share)) + PADDING)
    return widths


def set_column_widths(text: str, budget: int) -> str:
    """Rewrite the separator line of every pipe table, with dashes in proportion to the
    width of each column."""
    lines = text.split("\n")
    for index, line in enumerate(lines):
        if not re.fullmatch(r"\|(\s*-+\s*\|)+", line.strip()):
            continue
        # The rows of this table: the header above the separator and the rows below it.
        end = index + 1
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        rows = [lines[index - 1]] + lines[index + 1:end]
        cells = [[plain(cell) for cell in row.strip().strip("|").split("|")] for row in rows]
        widths = column_widths(cells, budget)
        lines[index] = "|" + "|".join("-" * width for width in widths) + "|"
    return "\n".join(lines)


def build(source: pathlib.Path) -> pathlib.Path:
    layout = LAYOUTS["short" if "short" in source.name else "full"]
    text = set_column_widths(source.read_text(), layout["budget"])
    # A number and its percent sign stay on one line.
    text = re.sub(r"(\d) %", "\\1\u00a0%", text)
    header = HEADER.replace(r"\TABLESIZE", layout["table"]).replace("FIGURES", layout["figures"])
    target = source.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as scratch:
        header_file = pathlib.Path(scratch) / "header.tex"
        header_file.write_text(header)
        subprocess.run(
            ["pandoc", "-f", "markdown", "-o", str(target), "--pdf-engine=xelatex",
             "-H", str(header_file), "-V", "papersize=a4",
             "-V", f"fontsize={layout['fontsize']}", "-V", f"geometry:margin={layout['margin']}",
             "-V", "mainfont=DejaVu Serif", "-V", "sansfont=DejaVu Sans",
             "-V", "monofont=DejaVu Sans Mono", "-V", "monofontoptions=Scale=0.82",
             "-V", "linkcolor=black"],
            input=text, text=True, check=True, cwd=FOLDER)
    return target


if __name__ == "__main__":
    for source in sorted(FOLDER.glob("v4-results-*.md")):
        print(build(source))
