# giacomodamicantonio.github.io

Personal website of Giacomo D'Amicantonio. Plain HTML and CSS, served as-is by GitHub Pages. There is no build step.

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole site: one page |
| `assets/style.css` | All styles, including dark mode and the phone layout |
| `assets/img/` | Portrait and the figures of the selected publications |
| `assets/fonts/` | Lato in three styles, with its licence (`OFL.txt`) |
| `tools/make_figures.py` | Draws the figures of the selected publications as SVG files |
| `tools/figure_sources/` | The real example images and numbers that the figures show, and where each one comes from |
| `404.html`, `robots.txt`, `sitemap.xml`, `favicon.svg` | Supporting files |
| `.nojekyll` | Tells GitHub Pages to serve the files without running Jekyll |

## Preview

```
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Common edits

**Add a news item.** Copy one `<li class="entry">` block in the News section of `index.html` and put the new one first. Keep six items: on a wide screen they are shown in two columns of three.

**Add a publication.** Copy one `<li class="entry pub">` block in "More publications". The papers are sorted by year, newest first. The year goes in the `entry__mark` div of the first paper of that year only; leave it empty for the others. Your own name is wrapped in `<strong>`. Google Scholar is the reference for the complete list.

**Selected publications.** Copy one `<li class="feature">` block. These are the main-conference papers, newest first. The venue is above the title, and a Highlight gets a `<span class="tag">`. Each one has a figure that shows the main idea of the paper, and a summary of two or three sentences. The summary first states the limitation of existing methods, and then what we do about it.

**Add or change a figure.** The figures are drawn by `tools/make_figures.py`, one function per figure, on a canvas of 480 × 300 units. Run

```
python3 tools/make_figures.py assets/img
```

to write the five `pub-*.svg` files again. The script uses only the Python standard library. It writes the images of `tools/figure_sources/` and the Lato font into each SVG, because an SVG that a page shows as an image cannot load other files. Reference a figure in the entry's `feature__fig` link, with `width="480" height="300"` and an `alt` text that says what the figure shows.

The figures follow these rules: ours is orange, existing or standard parts are blue, frozen parts are grey, and parts used only in training are dashed. Labels have one to three words and there are no sentences. A figure uses the same names as the summary next to it. Each figure follows one real example of its paper, from the input to the output. Therefore, an image or a curve in a figure is always taken from the paper, and `tools/figure_sources/README.md` says from where. A part for which the paper has no example is drawn as a plain sign, and never as an invented image.

**After any edit,** update the "Last updated" line in the footer and the `<lastmod>` date in `sitemap.xml`.

## Text

The text follows the scientific writing guide of the group: sentences of 15 to 25 words, the problem before the solution, explicit connectives, one name per concept, ordinary words, American spelling, and no dashes in sentences.

## Design rules

- A sticky bar with the section links, then the name, the role and one sentence in large text with the three research topics.
- The page is white, the text is black, and there is one sans-serif family: Lato, as in the CV. The figures use the same font.
- Colour is kept for the figures and two marks: links are dark blue (`#1a4080`), and "ours" is orange, as in the figures and the posters.
- Thin lines and round corners for figures and buttons. No shadows, gradients, icons or animation.
- A section title is plain, and can have one sentence beside it.
- Colours and widths are variables at the top of `assets/style.css`. Dark mode follows the system setting.
