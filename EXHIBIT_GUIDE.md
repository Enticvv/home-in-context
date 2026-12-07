# Home, in Context

**Same room. Different story.**  
BIOE 120 museum exhibit · Jude Welsch · Updated December 6, 2026

## Assignment deliverables

| Required deliverable | Where it is presented |
| --- | --- |
| 1. An interactive element | [Browser investigation](index.html): predict, reveal, compare, and remove wearable clues |
| 2. An exhibit that explains the concept | [Five display panels](exhibit.html) and [printable PDF](exhibit_panels.pdf); panels 1–3 explain the science and connect it to the interactive examples |
| 3. Audience, learning goals, expertise overlap, and proposed improvement budget | [Project overview](project.html#design), this guide, and panels 4–5 |
| 4. Who did what and how much | [Individual contribution](project.html#contributions), panel 5, and the contribution record below: Jude Welsch, 100% of student work |

## Intent and audience

Home sensors show events in a place. Wearable information can add context about a person's day and body. Combining the two can support better questions, while some explanations remain uncertain.

The intended audience is introductory college students with no background in home sensing; an interested high-school visitor should also be able to follow it. Two familiar situations, a labeled apartment, short questions, exact numbers, and immediate explanatory feedback make the reasoning approachable. Native buttons, radios, a sharing checkbox, text equivalents for charts, and an event-by-event alternative support different interaction needs. No audio is required.

This is an AI-assisted educational prototype. All scenario data are deterministic and fictional. Its examples illustrate reasoning; they are not findings from Jude's lab or a validated health system. No visitor answers are saved, and no personal wearable account is connected.

## Learning goals and visible evidence

| By the end, a visitor should be able to… | How the exhibit checks it |
| --- | --- |
| Identify a home observation and a wearable estimate | Select motion/contact icons; read the explicitly labeled step and heart-rate estimates |
| Distinguish a sensor event from an activity interpretation | Compare “Recorded clues,” “What they support,” and “Still unknown”; kitchen motion does not establish cooking |
| Explain how wearable context changes a conclusion | Predict, reveal, compare Day A and Day B, and answer each takeaway question |
| Name an uncertainty or an information-sharing choice | Remove wearable clues and explain why fewer conclusions remain supported |

## Visitor journey: approximately 2–3 minutes

| Time target | Visitor action | Intended learning |
| --- | --- | --- |
| 0–15 seconds | Read the hook; select **Start the investigation** | A home trace is a partial observation |
| 15–70 seconds | Play **A quiet evening**, choose an interpretation, reveal and compare earlier step estimates | A quiet evening alone does not describe the whole day |
| 70–115 seconds | Select **Next investigation** and explore **The same walk** | The same scripted movement can accompany different heart-rate estimates |
| 115–150 seconds | Try the sharing switch and answer a takeaway | Missing information limits conclusions; differences do not establish causes |

The pace is a design target, not a measured visitor completion time. Each replay compresses its simulated observation window into about 12 seconds. **Next event** provides a self-paced alternative, including the end-of-window checkpoint. Visitors can use the investigation buttons to jump between cases.

## The two investigations

### A quiet evening

Both days use one shared home-event array for the same fictional resident:

| Simulated time | Recorded observation |
| --- | --- |
| 18:00:00 | Front door opened |
| 18:00:05 | Front door closed |
| 18:00:10 | Hallway motion |
| 18:00:20 | Living-room motion |
| 18:01:20 | Living-room motion |
| After 18:01:20 through the current replay time | No additional motion events recorded; the absence duration is calculated from the clock |
| 18:10:00 | End-of-window playback checkpoint; not a sensor event |

Day A has **1,800** fictional estimated steps before 18:00; Day B has **12,800**. The examples assume the same recorded wearable coverage before 18:00. Steps do not measure all physical activity. The comparison supports different amounts of earlier recorded stepping; it does not establish why the person became quiet, exact posture, fatigue, or a diagnosis.

### The same walk

This is a **staged task** with the same route and timing, known from the script. Ambient sensors alone do not prove equal speed, gait, or effort.

| Time (s) | Home event | Day A estimate (bpm) | Day B estimate (bpm) |
| ---: | --- | ---: | ---: |
| 0 | Living-room motion | 88 | 116 |
| 12 | Hallway motion | 90 | 118 |
| 24 | Kitchen motion | 92 | 120 |
| 36 | Hallway motion | 90 | 118 |
| 48 | Living-room motion | 91 | 119 |
| 60 | End-of-window checkpoint, not a sensor event | 89 | 117 |

The final means are calculated from the arrays: 540/6 = **90 bpm**, 708/6 = **118 bpm**, and 118 − 90 = **28 bpm**. Before the endpoint, the chart and means include only samples at or before the displayed time. “Mean of six simulated estimates” describes an arithmetic sample mean, not a continuously measured physiological average.

The supported conclusion is that recorded heart-rate estimates differ during the same scripted task. The reason remains unknown. The comparison cannot identify fatigue, stress, illness, recovery, fitness, exercise intensity, or poor sleep.

### Information sharing

**Use wearable clues** changes only what fictional evidence is available on screen. Turning it off removes wearable values, charts, and dependent conclusions while keeping the home trace unchanged. Unavailable information is never replaced with zero. The control does not connect to, collect, delete, or change real personal data.

## Bioengineering and the research connection

Jude's research interests include combining home sensing with wearable context: earlier activity outside the home, differences in heart-rate response during comparable movement, and possible relationships between sleep and next-day routines. These interests motivate the demonstration; no particular lab hardware or working classifier is assumed.

| Area of overlap | Role in this exhibit | Contributor and background |
| --- | --- | --- |
| Bioengineering / physiology | Human activity, physiological signals, and limits of interpretation | Jude Welsch — Bioengineering |
| Computing / engineering | Sensor events, deterministic data processing, interaction logic | Jude Welsch — Bioengineering |
| Design / communication | Clear controls, accessible explanations, planned visitor evaluation | Jude Welsch — Bioengineering |

This individual project connects Jude's bioengineering background and home-sensing research interests with computation and communication. The categories describe overlapping areas of work within one person's project.

**Future research question, not a finding:** Across repeated days in the same person, is previous-night wearable-estimated sleep associated with next-day routines, pauses, or walking patterns? A study would need appropriate consent, validated measurements, recorded context, and a design that separates association from causation. This prototype does not test that question.

## Why this design fits a classroom

- A self-contained HTML application opens locally without a backend, installation, login, API keys, or internet. Inline SVG, CSS, JavaScript, and scenario data prevent missing external assets.
- Fixed examples make the comparison repeatable and explainable. One home-event array per investigation prevents the two days from silently diverging.
- Simulated data let visitors test an information-sharing choice without collecting personal health data.
- The apartment marks sensor events rather than showing an unsupported person sitting on the sofa or tracking precise continuous location.
- A common chart scale, written numbers, and solid/dashed heart-rate traces support comparison without relying only on color.
- The program separates available evidence from interpretations. Research systems may learn patterns from labeled examples; this exhibit uses simple rules and is not a trained model.
- Real homes can include multiple residents, visitors, or pets. Coverage, device wear, and missed measurements can make real interpretation harder than these examples.

## Current prototype cost

**Required new hardware: $0**, assuming an existing laptop and charger. Optional printing and mounting: approximately **$10–25** as a planning estimate. These are cost assumptions, not recorded purchases or actual expenses. Development time, paid labor, a new display, and a wearable purchase are excluded.

## Proposed improvement and budget

Add a **USB-powered tabletop sensor station** so visitors can trigger real motion and door-contact events, then compare those events with the simulated wearable scenarios. This is a proposed upgrade; it has not been built or purchased.

Physical triggering would connect an event to a measurement. Changing sensor placement would demonstrate coverage limits. Showing local processing would make the information path visible. The wearable data can remain fictional; buying the parts would not create a validated research system or automatic wearable integration.

Vendor prices rechecked December 6, 2026. The listed door-contact switch is currently out of stock; recheck availability or choose a suitable equivalent before purchase. Verify component compatibility before building.

| Item | Qty | Unit cost | Extended cost | Basis |
| --- | ---: | ---: | ---: | --- |
| [Adafruit PIR motion sensor, product 189](https://www.adafruit.com/product/189) | 3 | $9.95 | $29.85 | Vendor-listed |
| [Adafruit ESP32 Feather V2, product 5400, PCB antenna](https://www.adafruit.com/product/5400) | 1 | $19.95 | $19.95 | Vendor-listed |
| [Magnetic contact switch, product 375](https://www.adafruit.com/product/375) | 1 | $3.95 | $3.95 | Vendor-listed; out of stock |
| Breadboard, wires, USB cable/power, connection supplies | 1 allowance | $25.00 | $25.00 | Planning estimate |
| Mounting materials and simple enclosure | 1 allowance | $15.00 | $15.00 | Planning estimate |
| Exhibit printing/materials | 1 allowance | $15.00 | $15.00 | Planning estimate |
| **Subtotal** | | | **$108.75** | |
| Tax/shipping/variation allowance, 20% | | | $21.75 | Planning allowance |
| **Total estimate** | | | **$130.50** | |
| **Rounded proposed budget request** | | | **$150.00** | Planning request |

Borrow the laptop/display and retain the simulated wearable data. A new display, wearable, paid labor, and research deployment infrastructure are excluded. No purchase is needed to present the current exhibit.

### Scaling

Five similar classroom stations would use a planning budget near **$750** at $150 per station, assuming borrowed displays. Software can be reused; sensor kits and physical materials repeat at each station. This linear estimate does not include volume discounts or staffing.

A real home deployment needs a separate budget for room coverage, connectivity, power/batteries, installation, calibration, maintenance, secure data handling, and wearables if required. The tabletop price is not a per-home research deployment estimate.

## Contributions

**Confirmed by Jude on December 6, 2026:** this is an individual project. Jude Welsch is the sole student contributor and reports completing **100% of the student work**.

| Contributor | Background | Responsibility |
| --- | --- | --- |
| Jude Welsch | Bioengineering | Project concept and connection to home-sensing research |
| Jude Welsch | Bioengineering | Interactive program and fictional scenarios |
| Jude Welsch | Bioengineering | Exhibit panels, explanations, audience, and learning goals |
| Jude Welsch | Bioengineering | Proposed improvement, budget, and presentation preparation |
| **Total student contribution** | **Jude Welsch** | **100%** |

No additional teammates or hours are reported. The implementation and written materials included AI assistance, as documented in the project history. Jude directed the project and remains responsible for its final content and presentation. The proposed classmate test is separate from completed project work and is not recorded as performed.

## Proposed visitor test: two classmates

Ask two classmates to try the exhibit individually without coaching. Explain that the data are fictional; do not tell them the answers. Time their core path and ask: “What did the wearable information add?” and “What is still unknown?” Observe confusion around sensor events, the sharing switch, navigation, and reset. Ask one person to try the keyboard. Use their feedback to revise wording or placement, then recheck affected controls.

**No classmate test has been performed or claimed.**

| Participant alias | Date | Completion time | Main lesson in their own words | Confusing points | Proposed revision | Retest outcome |
| --- | --- | --- | --- | --- | --- | --- |
| ______ | ______ | ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ | ______ | ______ |

## Presenter script: approximately three minutes

**0–25 seconds — concept and audience:** “My exhibit is Home, in Context. It is for introductory college students and curious high-school visitors who have not studied home sensing. The main idea is that a sensor event is evidence, while an activity label or explanation needs additional support.”

**25–70 seconds — interactive element:** “First, watch a quiet evening and predict what the home events tell you. Now reveal the wearable clues. The home events are identical, but the fictional earlier step estimates are 1,800 and 12,800. A quiet evening alone cannot describe the whole day.”

**70–100 seconds — second comparison:** “In the second investigation, the scripted route and timing stay the same. Six fictional heart-rate estimates average 90 and 118 beats per minute. The response differs, but we do not know why. Removing wearable clues shows which conclusions depend on that information.”

**100–130 seconds — contextual exhibit and goals:** “The first three panels explain what the sensors measure, how the two investigations work, and what remains unknown. Visitors should identify the measurements, separate observations from interpretations, explain what wearable context adds, and recognize missing information. The questions and feedback check those ideas.”

**130–150 seconds — expertise overlap:** “The project connects my bioengineering background and home-sensing research interests with computation and communication: measuring the body, organizing sensor evidence, and making it understandable to visitors.”

**150–175 seconds — proposed improvement:** “I would request $150 for a tabletop sensor station. Motion sensors, a door switch, and a microcontroller would let visitors trigger real events. The estimate is $130.50 including a 20% tax and shipping allowance, using a borrowed laptop. This is a proposal; the hardware has not been bought or built.”

**175–185 seconds — contributions:** “This is an individual project. I am the sole student contributor and completed 100% of the student work across the program, exhibit, explanations, budget, and preparation.”

The timing is a rehearsal target, not a measured presentation. Use the live demo and the five panels while speaking. AI-assisted implementation and writing are documented in the contribution record above.

## Classroom setup and fallback

- Open `index.html` in a browser and test it with internet disconnected. The app itself requires no connection.
- Begin at the title screen. Place teaching panels 1–3 beside or behind the laptop; display project panels 4–5 alongside them.
- Bring the charger and a copy of the folder or ZIP. Test **Reset for next visitor** before presenting.
- Use **Next event** if a visitor prefers to avoid automatic replay.
- Print the supplied five-page PDF at **Actual size / 100%**, US Letter portrait. For HTML printing, use `exhibit.html`, Letter portrait, 100% scale, and disable browser headers and footers. The PDF is the fixed-layout print option.
- If the interaction fails, use the static comparison table at the bottom of `exhibit.html` (screen view) or the two scenario tables in this guide. Cover the wearable column, invite a prediction, then reveal it.
- The five-panel print job intentionally excludes the screen-only fallback table. Print the guide's scenario tables separately if you want that paper backup.
- Record any actual classmate feedback and complete the course's disclosure requirements before submission. The individual contributor is already confirmed.

## Sources and claim boundaries

1. Cook DJ, Crandall AS, Thomas BL, Krishnan NC. **CASAS: A Smart Home in a Box.** *Computer.* 2013;46(7):62–69. DOI: [10.1109/MC.2012.328](https://doi.org/10.1109/MC.2012.328). [Author-hosted paper](https://eecs.wsu.edu/~cook/pubs/computer12.pdf). **Source-derived claim:** home systems collect sensor events and use analysis to recognize activity. **Exhibit interpretation:** separate the event from an activity label. The paper does not supply the fictional data or validate this exhibit.
2. Shcherbina A, Mattsson CM, Waggott D, Salisbury H, Christle JW, Hastie T, Wheeler MT, Ashley EA. **Accuracy in Wrist-Worn, Sensor-Based Measurements of Heart Rate and Energy Expenditure in a Diverse Cohort.** *Journal of Personalized Medicine.* 2017;7(2):3. DOI: [10.3390/jpm7020003](https://doi.org/10.3390/jpm7020003). [Publication record](https://pubmed.ncbi.nlm.nih.gov/28538708/). **Source-derived claim:** wearable-derived metrics can be evaluated against reference measurements. **Exhibit interpretation:** label wearable outputs as estimates and avoid treating all metrics/devices as ground truth. The tested older devices do not establish accuracy for Jude's current wearable or these invented values.

Publication details and cited claim scope were checked against the source pages on November 23, 2026. Vendor sources support only the listed component prices. The visitor test, sensor upgrade, and sleep extension are proposals; no outcomes are reported for them.

## Rubric coverage

| Category | Weight | Deliverable evidence | Student action still needed |
| --- | ---: | --- | --- |
| Interactive element | 20% | Both investigations in `index.html`; choices, feedback, reveal, sharing, comparison, reset | Hosted keyboard, mobile, and zoom checks passed; complete the remaining presentation-laptop checks in README |
| Exhibit | 40% | Five panels in `exhibit.html` and the PDF; matching app explanations; sensors, physiology, computation, uncertainty, sources | Print and position the panels; confirm readability at the actual table |
| Design | 25% | Audience, goals, research link, expertise overlap, upgrade proposal, budget, scaling, test plan in this guide | Record actual visitor feedback |
| Presentation quality | 5% | Title screen, offline implementation, three-minute script, static comparison fallback | Rehearse and test on the presentation laptop |
| Contributions | 10% | Jude Welsch, sole student contributor; 100% of student work; specific responsibilities above | Update only if the actual contribution record changes |

Coverage of the supplied rubric is documented; no grade is guaranteed. See `README.md` for the actual technical verification and its limits.
