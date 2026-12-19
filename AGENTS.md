# Cybernetics Notes

Edit the manuscript in `Cybernetics/`. Its custom Markdown keeps figures, tables, and citations readable on GitHub and in Markdown editors.

## Build the website

Run these commands from the repository root with Python 3.12 or newer and Poetry.

```sh
poetry install --no-root
poetry run python compile.py
poetry run mkdocs build --strict
```

The compiler generates `docs/index.md` from the repository’s `README.md` and adjusts links to chapters in `Cybernetics/`. It keeps `Introduction.md` as a separate page, formats the BibTeX entries as linked references, and renders figures and tables with anchored captions. It copies assets except notebooks and hidden files. MkDocs writes the website to `site/`.

For a local preview, run `poetry run mkdocs serve` after compilation. Rerun `poetry run python compile.py` after editing the README or manuscript.

## Figures

Place a standalone SVG image above a blockquote. Start the caption with a link to the PDF and use the link title for the figure identifier.

```md
![Entropy as a function of event probability](assets/entropy_plot_en.svg)

> [Figure 1:](assets/entropy_plot_en.pdf "fig:entropy_plot_en")
Expected value of information $\langle I \rangle$ in units of $k$
as a function of the probability $p$ that the event occurs.
```

These paths assume the chapter is in `Cybernetics/` and both files are in `Cybernetics/assets/`. For an SVG-only figure, use the SVG for both links.

### Caption styles

For a single paragraph, place `>` on the first line alone or repeat it on each line.

```md
> [Figure 1:](assets/entropy_plot_en.pdf "fig:entropy_plot_en")
> Expected value of information $\langle I \rangle$ in units of $k$
> as a function of the probability $p$ that the event occurs.
```

The figure convention also allows nested markers such as `>>` or `>>>`. Keep the depth consistent across the caption.

```md
>> [Figure 1:](assets/entropy_plot_en.pdf "fig:entropy_plot_en")
>> Expected value of information $\langle I \rangle$ in units of $k$
>> as a function of the probability $p$ that the event occurs.
```

Leave a blank line after the caption before resuming the chapter text.

### Figure syntax

| Markdown field | Example | Purpose |
| --- | --- | --- |
| Image description | Entropy as a function of event probability | Alternative text |
| Image destination | `assets/entropy_plot_en.svg` | Inline preview |
| Link text | `Figure 1:` | Figure number displayed in Markdown |
| Link destination | `assets/entropy_plot_en.pdf` | PDF for readers and LaTeX |
| Link title | `fig:entropy_plot_en` | Unique, stable figure identifier |
| Remaining blockquote text | Expected value of information… | Caption with inline formatting and math |

### How it works

- **Preview.** Readers see the SVG inline and can click the figure number to open the PDF.
- **Identification.** Declare the identifier once in the caption link title. Keep it stable when the figure moves.
- **Compilation.** The compiler includes the PDF, preserves the alternative text, and converts the caption body to `\caption{...}` followed by `\label{fig:entropy_plot_en}`. LaTeX supplies the figure number.

## Tables

Place a blockquote below a Markdown table. Start the caption with a link to the data file and use the link title for a unique `tab:` identifier.

```md
| Probability $p$ | Information $I/k$ |
| --------------: | ----------------: |
|           1.000 |             0.000 |
|           0.500 |             0.693 |
|           0.250 |             1.386 |
|           0.125 |             2.079 |

> [Table 1:](assets/information.csv "tab:information")
Information $I = -k \ln p$ associated with an event of probability $p$,
expressed in units of $k$.
```

### Tables without a data file

If the table contains all the data readers need, use `#` as a placeholder in the caption link. The same [caption styles](#caption-styles) apply to figures and tables.

```md
> [Table 1:](# "tab:information")
> Information $I = -k \ln p$ associated with an event of probability $p$,
> expressed in units of $k$.
```

### Column alignment

Set each column's alignment in the separator row. The example above right-aligns both numeric columns.

| Markdown separator | Alignment | LaTeX column |
| --- | --- | --- |
| `:---` | Left | `l` |
| `:---:` | Center | `c` |
| `---:` | Right | `r` |

### How it works

- **Preview.** Readers see the table inline. When a CSV is available, they can follow the table number to open it.
- **Identification.** Keep the `tab:` identifier stable when the table moves or its number changes.
- **Compilation.** The compiler builds the LaTeX `tabular` environment from the Markdown rows and wraps it in a `table` environment. It converts the caption body to `\caption{...}` followed by `\label{tab:information}`. LaTeX supplies the table number.

## Citations & Bibliography

### In-text citations

Link to the bibliography file using the citation key as the URL fragment. The placement of parentheses distinguishes the two citation styles.

**Narrative citations** make the author part of the sentence.

```md
As shown by [Callen, 2006](References.md#callen2006thermodynamics), entropy reaches a maximum at equilibrium.
```

**Parenthetical citations** enclose the entire link in parentheses.

```md
The fundamental relation contains all thermodynamic information about a system ([Callen, 2006](References.md#callen2006thermodynamics)).
```

### Bibliography format

Store entries in `References.md`. Give each entry a level-two heading that exactly matches the key in the fenced BibTeX block below it.

````md
## callen2006thermodynamics

```bibtex
@book{callen2006thermodynamics,
  title={Thermodynamics \& an Introduction to Thermostatistics},
  author={Callen, Herbert B},
  year={2006},
  publisher={John Wiley \& Sons}
}
```
````

### How it works

- **Navigation.** Follow a citation link to jump to its heading in the bibliography. Editors that support Markdown heading completion can suggest keys after you type `#`.
- **Compilation.** The compiler converts citation links into LaTeX citation commands and collects the fenced BibTeX entries into a `.bib` file.
