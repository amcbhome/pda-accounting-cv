# Resume Template

A minimal React + Vite resume template that renders a print-ready A4 page. Edit one data file, run the dev server, export to PDF from your browser.

## Why this exists

Most resume builders lock your data in their platform. This is a tiny static React app — your resume lives in a single file (`src/data/resume.jsx`), you own the code, and you can deploy it anywhere that serves static files.

## Quickstart

```bash
# 1. Clone or copy this directory
# 2. Install deps
npm install

# 3. Start the dev server
npm run dev
# Opens http://localhost:5173 with placeholder "Jane Developer" data
```

Edit `src/data/resume.jsx` — the page hot-reloads as you type.

## Layout

```
┌─────────────────┬───────────────────────┐
│ column.left 30% │ column.right 70%      │
│ contact         │ full name             │
│ key skills      │ summary               │
│ additional      │ work experience       │
│ languages       │ projects              │
│ interests       │ education             │
│ certificates    │                       │
│ publications    │                       │
└─────────────────┴───────────────────────┘
         A4 page — 21cm × 29.7cm
```

## Data model

`src/data/resume.jsx` exports one object with these keys:

| Key | Shape | Notes |
|---|---|---|
| `fullName` | `string` | Rendered in the header, uppercase. |
| `summary` | `{ title, text }` | Short "about me" paragraph. |
| `contact` | `{ title, list: [{ text, url?, icon }] }` | `url` optional (phone/location don't need one). |
| `keySkills` | `{ title, list: [{ text }] }` | Default icon: filled check. |
| `additionalSkills` | `{ title, list: [{ text }] }` | Default icon: unfilled check. |
| `languages` | `{ title, list: [{ text }] }` | Default icon: comment bubble. |
| `interests` | `{ title, list: [{ text, icon? }] }` | Icon per item; falls back to a question mark. |
| `certificates` | `{ title, list: [{ text }] }` | Flatten everything (name, issuer, date, ID) into `text`. |
| `publications` | `{ title, list: [{ text, url?, icon }] }` | Articles, talks, write-ups. |
| `projects` | `{ title, list: [{ name, techList: string[], description, url? }] }` | Side projects, OSS. |
| `workExperience` | `{ title, list: [{ company, location, jobTitle, date: { start, end }, description }] }` | Most recent first. |
| `education` | `{ title, list: [{ institution, description, date: { start, end } }] }` | Degrees, bootcamps. |

**Dates** use `YYYY-MM` format (e.g. `2022-06`). For current roles, set `date.end` to the string `"Present"`.

**Icons** come from [`react-icons/fa`](https://react-icons.github.io/react-icons/icons/fa/). Import the ones you want at the top of `resume.jsx` and reference them inline.

## Customizing

- **Reorder sections:** edit `src/App.jsx`. Each `<Details/>` / `<Summary/>` / `<WorkExperience/>` call is a section. Move them around inside the left or right column div.
- **Add or remove sections:** delete the render line in `App.jsx` and the corresponding data key in `resume.jsx`. The components only render what you pass them.
- **Styling:** all CSS lives in `src/index.css`. It's plain CSS — edit colors, fonts, spacing directly.
- **Add a new section type:** create a component in `src/components/`, import it in `App.jsx`, pass it a data slice. Follow the pattern of `summary.jsx` for the simplest case.

## Export to PDF

The layout is sized for A4 and includes a `@media print` rule that hides development utilities. To export:

1. `npm run build && npm run preview`
2. Open the preview URL
3. **Cmd-P** (Mac) or **Ctrl-P** (Windows/Linux)
4. Destination: "Save as PDF"
5. Margins: None (or Default — the page already has internal padding)
6. Background graphics: On

## Verify a fresh install

After `npm install && npm run dev`, check that the page at http://localhost:5173 shows:
- Centered uppercase name "JANE DEVELOPER" in the header
- Left column: contact, skills, languages, interests, certificates, publications
- Right column: summary, three work entries (Acme Corp, Initech, Globex), two projects, one education entry
- Dates render as "Jun 2022 - Present" etc. (not "undefined" or "NaN")
- External links open in a new tab

If any of those are broken, your edits have left an invalid shape — revert and try again.

## Deploy

This is a static Vite build. `npm run build` produces `dist/`. Drop it on any static host:

- **Vercel / Netlify:** connect the repo, set build command `npm run build`, output directory `dist`.
- **GitHub Pages:** build locally, push `dist/` to a `gh-pages` branch (or use an action).
- **Any static host:** upload the `dist/` directory.

No environment variables. No backend. No tracking.

## Tech

- React 19
- Vite 7
- `react-icons` for icons
- Plain CSS (no framework)

No state management, no router, no tests. The whole runtime is your data file and a handful of presentational components.

## License

Pick whichever open source license you prefer and drop it here. MIT is a safe default.
