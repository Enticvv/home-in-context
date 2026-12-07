# Home, in Context

An interactive bioengineering museum exhibit for BIOE 120. **Same room. Different story.**

Explore how identical home-sensor events can accompany different earlier activity or heart-rate responses. Two short investigations use fictional data to separate recorded clues, supported interpretations, and what remains unknown.

**Try the live exhibit:** [Home, in Context](https://enticvv.github.io/home-in-context/)

**Review the assignment deliverables:** [Project overview](project.html) · **Individual contributor:** Jude Welsch (100% of student work)

**Review the project:** [Design and presentation guide](EXHIBIT_GUIDE.md) · [Printable panels (PDF)](exhibit_panels.pdf) · [Project summary](PROJECT_SUMMARY.md)

## Open it offline

1. On GitHub, select **Code → Download ZIP**, then extract the downloaded folder. Use a fresh download to include the five-panel revision.
2. Double-click **index.html**. If it opens in an editor, right-click it and choose **Open With → Safari** or **Google Chrome**.
3. Select **Start the investigation**.

There is no installation, terminal command, backend, login, API key, or internet requirement. Keep all HTML files and `exhibit_panels.pdf` in the same folder so the resource links work. The interactive app's data, graphics, styles, and code are all contained in `index.html`.

## What is included

| File | Purpose |
| --- | --- |
| `project.html` | Four assignment deliverables, audience, learning goals, expertise, proposed budget, and individual contribution |
| `project_materials.py` | Shared content and generator for the overview and two project panels |
| `index.html` | Both interactive investigations, floor plan, replay, comparison, sharing choice, feedback, explanations and sources |
| `exhibit.html` | Five printable panels: three teaching panels, audience/goals/expertise, and budget/contributions; plus a static fallback |
| `EXHIBIT_GUIDE.md` | Design statement, audience, learning goals, budget, scaling, expertise overlap and individual contribution, script, sources and rubric checklist |
| `exhibit_panels.pdf` | Fixed five-page US Letter print version included in the repository and transfer ZIP |
| `verify_exhibit.cjs` | Optional dependency-free Node logic/state checks |
| `build_exhibit_materials.py` | Optional dependency-free Python generator for the panels and vector PDF |

The repository includes the complete application and its companion materials. All scenario data are fictional; no participant data or connected health accounts are included.

## During class

- **Play / Pause:** automatically replay the current observation window. Each full replay takes about 12 seconds. The quiet-evening replay gives event transitions equal screen time and compresses the long quiet interval more; use the displayed simulated clock for event times.
- **Next event:** advance at your own pace, including the non-sensor endpoint. Six presses from the starting state complete either case.
- **Restart investigation:** clear the current case's time, answers, and revealed context.
- **Reveal wearable clues:** available after observing the window and choosing an initial interpretation. Unsupported choices receive an explanation and can be changed.
- **Day A / Day B / Compare:** select visible evidence. Choose Compare to answer the shared-data takeaway question.
- **Use wearable clues:** remove or restore fictional wearable evidence; home events do not change.
- **Next investigation:** proceed after a supported takeaway answer. The investigation buttons also allow a direct jump.
- **Reset for next visitor:** return to the title screen and clear responses. Nothing is stored between visitors.
- **How it works:** read the explanations and expand Sources. Opening the explanation pauses playback. External source links need internet; the exhibit does not.

Use Tab / Shift+Tab to move between native controls, Space for a checkbox or focused button, arrow keys within a radio group, and Enter to activate a button. Escape closes the explanation dialog. Both investigations, the sample table, information-sharing choice, finish, and reset were completed using only the keyboard in Chrome on December 6, 2026.

## Print

**Preferred:** open [exhibit_panels.pdf](exhibit_panels.pdf) and print all five pages at **Actual size / 100%**, US Letter portrait.

**Alternative:** open `exhibit.html`, select **Print five panels**, and choose Letter, portrait, 100% scale, with browser headers and footers off. Chrome's print preview was verified to contain exactly five pages. The provided PDF also has a fixed five-page layout and was visually inspected.

Place teaching panels 1–3 beside or behind the laptop and project panels 4–5 alongside them. Source notes are compact; the main explanations use larger text. Grayscale printing keeps text labels and boundaries, though a physical print has not been inspected.

## If something goes wrong

1. Select **Restart investigation** or **Reset for next visitor**.
2. If necessary, reload the browser tab or reopen `index.html`. No answers need to be recovered.
3. If JavaScript is disabled, enable it for this local file or use the static material.
4. Open `exhibit.html` and scroll to **If the laptop is unavailable**. The guide also has both scenario tables. Cover the wearable values, ask for a prediction, then reveal them.

No hosted site, QR code, or deployment URL is needed. No hardware purchases or actual wearable connection are part of this prototype.

## Public links and hosted check — December 6, 2026

- **Public repository:** [Enticvv/home-in-context](https://github.com/Enticvv/home-in-context)
- **Live exhibit:** [enticvv.github.io/home-in-context](https://enticvv.github.io/home-in-context/)
- The 40 focused logic checks were rerun and passed.
- The hosted exhibit was checked in Chrome: the landing screen, both event sequences, initial-answer feedback, wearable reveals, quiet-evening sharing removal, and the walking investigation's takeaway and finish screen worked in the observed interactions. The revealed values were 1,800/12,800 steps and 90/118 bpm, with the 28 bpm difference shown correctly.
- Both investigations were completed at a 390 × 844 phone viewport. The app, project overview, and all five HTML panels fit the viewport without horizontal overflow.
- Both investigations, sensor explanations, radio answers, sharing removal, the sample table, finish, and reset were completed using only the keyboard. A visible focus outline was checked. Escape closed the help dialog and returned focus to its opener.
- Chrome's actual page zoom was set to 200%. The app, project overview, and panels reflowed without horizontal overflow at the resulting 756 CSS-pixel width. Zoom and viewport overrides were restored afterward.
- The HTML print button opened Chrome's print preview with exactly five pages. At normal desktop size, all five panels' content blocks stayed above their footers and within page boundaries.
- GitHub Pages deployment succeeded for the revised site. These checks do not establish direct offline browser operation, physical print quality, screen-reader usability, or human learning outcomes.

## Actual verification — November 23, 2026

**40 focused checks passed** using `node verify_exhibit.cjs`. The test runs the app's own JavaScript with a lightweight DOM stub and a controlled timer. It checks logic and rendered strings; it does not replace a browser.

| Check | Result and scope |
| --- | --- |
| JavaScript syntax and initial state | Passed in Node |
| Both complete investigation paths | Passed with simulated button/change events and feedback in the DOM stub |
| Identical home evidence across days, reveal and sharing | Passed for both cases at multiple times |
| Future evidence excluded | Checked at every whole simulated second for home events and heart-rate samples |
| Arithmetic | Final means 90 and 118 bpm; difference 28 bpm; partial sample means verified |
| Missing information | Values and dependent displayed conclusions removed; unavailable represented without zero substitution |
| Play, pause, replay, Next event, restart, reset | Passed with controlled timers, including repeated Play calls and endpoint handling |
| Opening event visibility | Quiet replay keeps the initial contact event visible before advancing |
| No saved answers or external runtime dependencies | Source inspection found no storage, fetch, remote scripts, remote fonts, or external image loads |
| App/panel content parity | All three explanatory texts match; original body lengths were 110, 107, and 108 words; the revised first panel has 114 words |
| PDF panels | Three vector pages created; every panel rendered to PNG with the macOS PDF renderer and visually inspected for clipping, spacing, and readability |
| Budget | Subtotal $108.75; 20% allowance $21.75; total $130.50; five $150 allowances = $750 |
| Sources and scope | Publication details and vendor price pages checked; fictional data separated from source claims |

**Verification limit:** On November 23, the environment rejected starting a local preview server, and browser policy blocked opening a `file:` URL. A December 6 attempt to open the local file was also blocked by browser automation policy. The hosted checks above verify the live HTTPS version. Actual offline launch, physical prints, screen-reader use, and classmate testing remain unverified. Complete the remaining checks on the presentation laptop.

### Manual check before submission

- [ ] Disconnect the internet and open all three HTML pages from disk.
- [ ] Complete both investigations; try an unsupported answer and then a supported answer.
- [ ] Replay after revealing context; confirm that later samples and final means disappear until their time.
- [ ] Unshare the wearable; try all three day controls and confirm hidden values stay unavailable.
- [x] Use only the keyboard to complete the core flow and reset it — verified in hosted Chrome on December 6.
- [x] Inspect at a normal laptop size, a phone-width window, and 200% zoom — verified in Chrome without horizontal clipping.
- [x] Confirm exactly five pages in HTML print preview — verified in Chrome; the provided PDF was also visually inspected.
- [ ] Inspect a physical print and recheck the exhibit on the presentation laptop.
- [ ] Run the proposed two-classmate test and rehearse the script. Jude is the confirmed sole student contributor.

## Optional maintenance

To re-run focused checks with Node already installed:

```sh
node verify_exhibit.cjs
```

To regenerate the printable HTML and PDF with Python 3 already installed:

```sh
python3 build_exhibit_materials.py exhibit_panels.pdf
```

To keep the PDF elsewhere, pass the desired PDF path as the output argument. An optional second argument writes individual-page PDFs into a scratch directory for visual review.

### Customize without breaking the lesson

Edit the `CASES` data near the bottom of `index.html` to change fictional values or questions. Keep exactly one `homeEvents` array per case so the two days remain comparable. Heart-rate means derive from the samples, but the guide's tables and static fallback must be updated if values change.

Edit `PANEL_COPY` in `index.html` for explanations, then regenerate the print materials so they stay matched. The individual contribution record in `EXHIBIT_GUIDE.md` reflects Jude's confirmation of 100% of student work; it separately documents AI assistance. Keep that record factual when revising it.

After substantive edits, repeat the relevant logic checks and the affected manual browser/print checks. Keep the data label and evidence limitations visible.

## December 6 assignment revision

The project overview makes all four assignment deliverables explicit. Teaching panel 1 states the measurement-versus-interpretation concept. Two added panels cover the audience, learning goals, expertise overlap, the $150 proposed upgrade, and Jude's individual contribution. The five-panel PDF replaces the earlier three-panel version. Scenario values and investigation logic are unchanged.

All five revised PDF pages were rendered and visually inspected on December 6, 2026. All 40 existing logic/state checks passed after the navigation and panel-copy changes. Local links and section anchors in the three HTML pages were checked.

The revised project overview loaded in Chrome. Its learning-goal and budget sections were visually inspected, and the links between the overview, panels, and interactive app worked. Follow-up checks covered phone layouts, a complete keyboard-only path, 200% zoom, and five-page HTML print preview as recorded above. Offline launch and human presentation checks remain separate.
