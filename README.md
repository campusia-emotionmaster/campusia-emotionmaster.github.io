# CampusIA EMOTION

Catalogue of interactive learning apps for the **Erasmus Mundus Joint Master in Skin Health and Care (EMOTION)**: one app per course, built with its teaching staff from the official syllabus.

**https://campusia-emotionmaster.github.io/**

Universities of the programme: Università del Piemonte Orientale (UPO, Novara), Universidad Miguel Hernández (UMH, Elche) and Université de Namur (UNamur). This is a teaching-innovation initiative by lecturers of the master; it is not an official website of the EMOTION consortium.

## How it is organised

- Each app lives in its own repository of this organisation, named `umh<code>` after the UMH course code (for example [`umh8694`](https://github.com/campusia-emotionmaster/umh8694)), and is published at `https://campusia-emotionmaster.github.io/umh<code>/`.
- Every app is a single HTML file that runs in the browser, in English (default), Spanish and Portuguese. Practice, simulations and progress work without an AI key; the student's own key (OpenAI, Google Gemini or Anthropic Claude) switches on a **structured AI tutor** following the design of Kestin et al. (2025), *Scientific Reports* 15, 17458, [doi:10.1038/s41598-025-97652-6](https://doi.org/10.1038/s41598-025-97652-6).
- Authors: Fernando Borrás Rocher (development, UMH) and the lecturers of each course, with ORCID. Each app has a Zenodo DOI and the MIT licence.

## Updating the catalogue

`index.html` is generated; do not edit it by hand.

```bash
python3 herramientas/build_portal.py
```

Sources in `datos/`:

| File | Content |
|---|---|
| `asignaturas.json` | One entry per course: UMH code, UPO code, names (en/es/pt), year and term, university, ECTS |
| `profesorado.csv` | Teaching staff per course with ORCID, role and where the information comes from |
| `publicadas.json` | For each published app: `url`, `repo`, `doi`, `version`, `anio`, `desc` and `titulo` in en/es/pt |

Template and styles are in `herramientas/` (`plantilla.html`, `base.css`, `clave.html`).

## Licence

MIT. See [LICENSE](LICENSE).
