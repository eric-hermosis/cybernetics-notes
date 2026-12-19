## Citations & Bibliography

This repository uses a custom Markdown flavor that keeps citations human-readable in plain text, supports native click-to-jump navigation in standard Markdown editors, and compiles cleanly to LaTeX and BibTeX.

In-Text Citations

Citations use standard Markdown link syntax targeting the bibliography file and the entry's citation key as an anchor (#key):
* Explicit (Narrative): Use when the author's name is part of the sentence grammar.markdown

```md
As shown by [Callen, 2006](References.md#callen2006thermodynamics), entropy reaches a maximum at equilibrium.
```

* Implicit (Parenthetical): Use when the citation sits at the end of a clause or sentence.markdown

```md
The fundamental relation contains all thermodynamic information about a system ([Callen, 2006](References.md#callen2006thermodynamics)).
Use code with caution.
```

Bibliography Format (.bib.md)

Store references in a .bib.md file using each citation key as a heading (#) above its fenced bibtex code block:
markdown

````md
## callen2006thermodynamics
```bibtex
@book{callen2006thermodynamics,
  title={Thermodynamics \& an introduction to thermostatistics},
  author={Callen, Herbert B},
  year={2006},
  publisher={John wiley \& sons}
}
```
````

### How It Works

* **Editor Navigation:** Because the bibliography uses a `.md` extension and `## key` headings, standard Markdown editors natively support `#` autocomplete and Ctrl/Cmd+Click jump-to-entry.
* **Compilation:** During the build step, the compiler converts explicit and implicit citation links into their corresponding LaTeX `\cite` commands and extracts the fenced `bibtex` code blocks into a standard `.bib` file.
