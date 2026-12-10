# Caliber Education website

A 5-page static website for Caliber Education, Pallikaranai, Chennai: specialised coaching in Mathematics.

| Page | File |
| --- | --- |
| Home | `index.html` |
| About us | `about.html` |
| Courses | `courses.html` |
| Gallery | `gallery.html` |
| Contact us | `contact.html` |

Shared files: `styles.css` (design and animations), `main.js` (page transitions, menu, syllabus tabs, gallery viewer, enquiry form), `assets/` (logo and gallery images).

## Run it locally

From this folder:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000 in your browser.

## Edit the content

The pages are generated from `build.py`, which holds the shared header, footer and every page's text. Edit it, then rebuild:

```bash
python3 build.py
```

The grade-wise syllabus (Grades 7 to 12) lives in `main.js`, in the `SYL` list.

## Enquiry form

The site is static, so the form doesn't send on its own: it opens WhatsApp (+91 80560 01503) or email (caliber4edu@gmail.com) with the parent's details filled in.
