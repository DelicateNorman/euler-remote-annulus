"""Typeset the manuscript with Pandoc and pdfLaTeX."""

from pathlib import Path
from subprocess import run

parts = "question rates jets source fields analytic ode first second collision limit response modes packets interpolation cancel directions construction columns matrices laws covering pair thin scope".split()
pages = [Path(p + ".md").read_text().strip() for p in parts]
Path("submission").mkdir(exist_ok=True)
Path("submission/proof.md").write_text("\n\n".join(pages) + "\n")
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=20mm",
        "-V",
        "papersize:b5",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(pages),
    text=True,
    check=True,
)
