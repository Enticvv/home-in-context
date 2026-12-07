"""Shared project overview and two additional exhibit panels (standard library only)."""
from decimal import Decimal
from html import escape

AUDIENCE = 'Introductory college students and interested high-school visitors with no background in home sensing.'
GOALS = [
    ('Identify the measurements', 'Name a home-sensor event and a wearable estimate.'),
    ('Separate evidence from interpretation', 'Explain why kitchen motion alone does not establish cooking.'),
    ('Explain what context adds', 'Compare identical home events with different earlier steps or heart-rate estimates.'),
    ('Recognize the limits', 'Name an unknown cause and explain why unshared information is unavailable, not zero.')
]
EXPERTISE = [
    ('Bioengineering and physiology', 'Interpret activity and heart-rate estimates in relation to the human body.'),
    ('Sensing and computation', 'Organize timed sensor events and compare two sources of evidence.'),
    ('Design and communication', 'Use a familiar home, short questions, and feedback to make the concept understandable.')
]
BUDGET = [
    ('PIR motion sensors', 3, Decimal('9.95'), 'Vendor price', 'https://www.adafruit.com/product/189'),
    ('ESP32 Feather V2, PCB antenna', 1, Decimal('19.95'), 'Vendor price', 'https://www.adafruit.com/product/5400'),
    ('Magnetic door-contact switch', 1, Decimal('3.95'), 'Vendor price; out of stock', 'https://www.adafruit.com/product/375'),
    ('Breadboard, wires, USB power/cable', 1, Decimal('25.00'), 'Planning allowance', ''),
    ('Mounting materials and enclosure', 1, Decimal('15.00'), 'Planning allowance', ''),
    ('Printing and exhibit materials', 1, Decimal('15.00'), 'Planning allowance', '')
]
SUBTOTAL = sum(q * cost for _, q, cost, _, _ in BUDGET)
CONTINGENCY = SUBTOTAL * Decimal('.20')
TOTAL = SUBTOTAL + CONTINGENCY
REQUEST = Decimal('150.00')
CHECK_DATE = 'December 6, 2026'
TASKS = [
    'Project concept and home-sensing research connection',
    'Interactive program and fictional scenarios',
    'Exhibit panels, explanations, and learning goals',
    'Upgrade proposal, budget, and presentation preparation'
]

def money(x):
    return '$' + format(x, '.2f')

def budget_rows(compact=False):
    rows = []
    for name, qty, cost, basis, url in BUDGET:
        label = f'<a href="{url}">{escape(name)}</a>' if url else escape(name)
        detail = '' if compact else f'<td>{escape(basis)}</td>'
        rows.append(f'<tr><th scope="row">{label}</th><td>{qty}</td><td>{money(cost)}</td><td>{money(qty * cost)}</td>{detail}</tr>')
    for label, amount in [('Subtotal', SUBTOTAL), ('Tax / shipping allowance, 20%', CONTINGENCY), ('Estimated total', TOTAL), ('Proposed budget request', REQUEST)]:
        extra = '' if compact else '<td></td>'
        rows.append(f'<tr class="total"><th colspan="3" scope="row">{label}</th><td>{money(amount)}</td>{extra}</tr>')
    return ''.join(rows)

OVERVIEW_CSS = '''
:root{--paper:#f7f5ef;--ink:#192d38;--muted:#52646c;--line:#cbd2cf;--teal:#096b61;--mint:#e4f0e9;--lilac:#eee7f6}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.55 -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}a{color:var(--teal);text-underline-offset:4px}a:focus-visible,button:focus-visible{outline:3px solid #b76c13;outline-offset:4px}h1,h2,h3,p{margin-top:0}h1,h2{font-family:Georgia,serif;font-weight:400;letter-spacing:-.035em;line-height:1.08}h1{font-size:clamp(46px,6vw,76px);max-width:830px;margin:24px 0}h2{font-size:38px;margin-bottom:25px}h3{font-size:21px;margin-bottom:12px}p{margin-bottom:17px}.wrap{max-width:1150px;margin:auto;padding:0 34px}.mast{border-bottom:1px solid var(--line);padding:20px 0;display:flex;justify-content:space-between;gap:25px;flex-wrap:wrap}.mast nav{display:flex;gap:22px;flex-wrap:wrap;font-size:15px}.brand{font-weight:750}.hero{padding:65px 0 40px}.eyebrow{font-size:13px;font-weight:750;letter-spacing:.13em;text-transform:uppercase;color:var(--teal)}.lead{font-size:23px;max-width:850px}.muted,.note{color:var(--muted)}.note{font-size:14px}.jump{display:flex;gap:18px 25px;flex-wrap:wrap;padding:20px 0 26px;font-size:15px;border-top:1px solid var(--line)}section{padding:48px 0;border-top:1px solid var(--line);scroll-margin-top:20px}.section-title{display:flex;gap:20px;align-items:baseline}.number{font:23px Georgia,serif;color:var(--teal)}.columns{display:grid;grid-template-columns:1fr 1fr;gap:44px}.columns.wide{grid-template-columns:.9fr 1.3fr}.button{display:inline-block;background:var(--teal);color:white;padding:12px 20px;border-radius:6px;text-decoration:none;font-weight:650}.button.secondary{background:transparent;border:1px solid var(--teal);color:var(--teal)}.actions{display:flex;flex-wrap:wrap;gap:14px;margin:22px 0}.steps{margin:0;padding-left:22px}.steps li{padding-left:6px;margin-bottom:12px}.comparison{margin:26px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:0;border:1px solid var(--line)}.comparison article{padding:24px}.comparison article+article{border-left:1px solid var(--line)}.values{font:36px/1.2 Georgia,serif;color:var(--teal);margin:12px 0}.values small{font:15px -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;color:var(--muted)}.concept{background:var(--mint);padding:25px 28px;font-size:22px;border-left:4px solid var(--teal);margin-bottom:28px}.panel-map{width:100%;border-collapse:collapse;font-size:16px}th,td{text-align:left;vertical-align:top;padding:12px 10px;border-bottom:1px solid var(--line)}thead th{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}tbody th{font-weight:600}.table-wrap{overflow:auto}.budget{width:100%;border-collapse:collapse;font-size:15px}.budget td:nth-child(2),.budget td:nth-child(3),.budget td:nth-child(4){white-space:nowrap}.budget .total:last-child{background:var(--mint);font-weight:750}.subsection{margin-top:32px}.goals{list-style:none;padding:0;margin:0;counter-reset:goals}.goals li{counter-increment:goals;position:relative;padding:0 0 18px 35px;margin:0 0 17px;border-bottom:1px solid var(--line)}.goals li:before{content:counter(goals);position:absolute;left:0;color:var(--teal);font:24px Georgia,serif}.goals strong{display:block}.expertise{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin:25px 0}.expertise article{border-top:3px solid var(--teal);padding-top:18px}.expertise p{font-size:16px}.budget-request{font:50px Georgia,serif;color:var(--teal);margin:22px 0 8px}.contribution{display:flex;align-items:baseline;gap:28px;flex-wrap:wrap;margin:15px 0 28px}.contribution strong{font:52px Georgia,serif;color:var(--teal)}.contribution span{font-size:20px}.source-list{font-size:14px;padding-left:20px}.source-list li{margin-bottom:14px}.footer{border-top:1px solid var(--line);padding:25px 0;color:var(--muted);font-size:13px}.skip{position:absolute;left:20px;top:-100px;background:white;padding:10px}.skip:focus{top:10px}@media(max-width:760px){.wrap{padding:0 20px}.hero{padding:36px 0 25px}.columns,.columns.wide,.expertise,.comparison{grid-template-columns:1fr;gap:25px}.comparison{gap:0}.comparison article+article{border-left:0;border-top:1px solid var(--line)}h2{font-size:31px}.lead{font-size:20px}.budget{font-size:13px}th,td{padding:9px 7px}section{padding:32px 0}}@media print{body{font-size:11pt;background:white}.wrap{max-width:none;padding:0}.mast,.jump,.actions,.skip{display:none}.hero{padding:0 0 12px}h1{font-size:30pt}h2{font-size:22pt}.lead{font-size:14pt}section{padding:20px 0}.columns,.columns.wide{display:block}.expertise{gap:20px}.table-wrap{overflow:visible}.budget{font-size:10pt}.note,.source-list{font-size:9pt}tr,.goals li,.expertise article{break-inside:avoid}@page{size:letter;margin:.6in}}
'''

def render_overview():
    goals = ''.join(f'<li><strong>{a}</strong>{b}</li>' for a, b in GOALS)
    expertise = ''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a, b in EXPERTISE)
    tasks = ''.join(f'<li>{x}</li>' for x in TASKS)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="The audience, learning goals, exhibit design, proposed budget, and individual contribution for Home, in Context."><title>Home, in Context - Project overview</title><style>{OVERVIEW_CSS}</style></head><body><a class="skip" href="#main">Skip to project overview</a><div class="wrap"><header class="mast"><a class="brand" href="index.html">Home, in Context</a><nav aria-label="Project resources"><a href="index.html">Interactive exhibit</a><a href="exhibit.html">Exhibit panels</a><a href="exhibit_panels.pdf">Printable PDF</a></nav></header><main id="main"><div class="hero"><div class="eyebrow">BIOE 120 / Individual museum exhibit</div><h1>Home sensing needs context</h1><p class="lead">Home sensors record events in a place. Wearables add information about a person's day and body. This exhibit teaches how those clues can be combined, and where interpretation must stop.</p><p class="muted">Jude Welsch / Bioengineering</p></div><nav class="jump" aria-label="Overview sections"><a href="#interactive">1. Interactive element</a><a href="#concept">2. Exhibit concept</a><a href="#design">3. Audience, goals and budget</a><a href="#contributions">4. Contributions</a></nav>
<section id="interactive"><div class="section-title"><span class="number">01</span><h2>Make a prediction, then add evidence</h2></div><div class="columns"><div><p>The interactive element is a browser program with two short investigations. Visitors watch the same home events on two days, choose an interpretation, and reveal fictional wearable information.</p><div class="actions"><a class="button" href="index.html">Start the interactive exhibit</a></div><p class="note">Designed for a 2-3 minute visit. All scenario data are fictional. The program uses fixed examples; it is not a trained AI model.</p></div><ol class="steps"><li><strong>Observe:</strong> replay door and motion events or advance one event at a time.</li><li><strong>Predict:</strong> decide what the home clues support.</li><li><strong>Reveal and compare:</strong> examine earlier steps or heart-rate estimates for Day A and Day B.</li><li><strong>Reconsider:</strong> remove wearable information and explain which conclusions are no longer supported.</li></ol></div><div class="comparison"><article><h3>A quiet evening</h3><p>Identical home events follow different amounts of earlier recorded stepping.</p><p class="values">1,800 / 12,800 <small>estimated steps</small></p><p class="note">Lesson: a quiet evening alone does not describe the whole day.</p></article><article><h3>The same walk</h3><p>The same scripted route and timing accompany different heart-rate estimates.</p><p class="values">90 / 118 <small>bpm sample means</small></p><p class="note">Lesson: the response differs; its cause remains unknown.</p></article></div></section>
<section id="concept"><div class="section-title"><span class="number">02</span><h2>The exhibit explains the clues</h2></div><p class="concept">A measurement is evidence. An activity label or explanation is an interpretation that needs support.</p><p>Motion and door-contact sensors create timed events. A wearable provides estimates such as steps or heart rate. Comparing these sources gives context, but does not by itself reveal exact activities, intentions, or causes.</p><p>The three teaching panels belong beside the interactive laptop. Two project panels explain the design and proposed next version.</p><div class="table-wrap"><table class="panel-map"><thead><tr><th>Display panel</th><th>Connection to the interaction</th></tr></thead><tbody><tr><th scope="row">1. What can a home tell us?</th><td>Defines a sensor observation before visitors predict an activity.</td></tr><tr><th scope="row">2. Follow the clues</th><td>Explains the controls and the two comparisons.</td></tr><tr><th scope="row">3. More context, better questions</th><td>Connects the reveal and sharing choice to evidence, uncertainty, and bioengineering.</td></tr><tr><th scope="row">4. Who is this exhibit for?</th><td>States the audience, learning goals, and overlap in expertise.</td></tr><tr><th scope="row">5. Build the next prototype</th><td>Presents the upgrade budget and individual contribution.</td></tr></tbody></table></div><div class="actions"><a class="button secondary" href="exhibit.html">Read the display panels</a><a href="exhibit_panels.pdf">Download all five panels</a></div></section>
<section id="design"><div class="section-title"><span class="number">03</span><h2>Design for learning</h2></div><div class="columns wide"><div><h3>Intended audience</h3><p>{AUDIENCE}</p><p>A familiar apartment, short questions, labeled measurements, and immediate explanations make the examples approachable. Visitors can advance at their own pace; no audio is required.</p><h3 class="subsection">How learning is checked</h3><p>Initial predictions and takeaway questions ask visitors to apply the concept. Removing the wearable clues tests whether they recognize a limit of the available evidence.</p><p class="note">These are learning checks built into the design. No measured improvement in visitor learning is claimed.</p></div><div><h3>By the end, a visitor should be able to:</h3><ol class="goals">{goals}</ol></div></div><h3 class="subsection">Overlap in expertise</h3><p>Jude's bioengineering background and interest in home-sensing research connect three areas of work within one individual project.</p><div class="expertise">{expertise}</div><div class="subsection"><h3>Proposed improvement: a tabletop sensor station</h3><p>Add three motion sensors, a door-contact switch, and a USB-powered microcontroller so visitors can trigger real events. The display would pair those events with the existing fictional wearable examples. This makes the connection between physical action and sensor measurement visible.</p><div class="table-wrap"><table class="budget"><caption class="note">Proposed purchases and allowances, USD</caption><thead><tr><th>Item</th><th>Qty</th><th>Unit</th><th>Extended</th><th>Basis</th></tr></thead><tbody>{budget_rows()}</tbody></table></div><p class="note">Vendor prices checked {CHECK_DATE}. The listed contact switch is out of stock; confirm availability or a suitable equivalent before buying. Materials are estimates. The $150 request leaves $19.50 beyond the $130.50 estimate.</p><p>Borrow an existing laptop and charger. The current software needs no new hardware. This is a proposed upgrade; the station has not been built or purchased. A new wearable, paid labor, and a research deployment are outside this budget.</p></div></section>
<section id="contributions"><div class="section-title"><span class="number">04</span><h2>Individual contribution</h2></div><div class="contribution"><strong>100%</strong><span>of student project work<br><b>Jude Welsch</b>, Bioengineering</span></div><p>Jude is the sole student contributor and is responsible for all project areas:</p><ul>{tasks}</ul><p class="note">Contribution share confirmed by Jude on {CHECK_DATE}. Implementation and writing included AI assistance. No additional teammates, hours, or visitor-test outcomes are claimed.</p></section>
<section id="sources"><h2>Research behind the concept</h2><ol class="source-list"><li><a href="https://doi.org/10.1109/MC.2012.328">Cook et al. (2013). CASAS: A Smart Home in a Box.</a> Home-sensor events and activity recognition. The research does not supply the fictional scenarios.</li><li><a href="https://doi.org/10.3390/jpm7020003">Shcherbina et al. (2017). Accuracy in Wrist-Worn, Sensor-Based Measurements of Heart Rate and Energy Expenditure in a Diverse Cohort.</a> Wearable estimates require comparison with reference measurements. This study does not validate the exhibit or a current device.</li></ol><p class="note">The exhibit's learning activities and proposed upgrade are design choices. The scenario numbers are teaching examples, not research findings.</p></section></main><footer class="footer">Home, in Context / BIOE 120 / Simulated demonstration with fictional data</footer></div></body></html>'''

EXTRA_CSS = '''.project-panel h2{font:25px Georgia,serif;margin:16px 0 8px}.project-panel h3{font-size:17px;margin:10px 0 4px}.project-panel p,.project-panel li{font-size:16px;line-height:1.45;margin:0 0 8px}.project-panel ul,.project-panel ol{margin:0 0 14px;padding-left:22px}.project-panel table{width:100%;border-collapse:collapse;font-size:13px}.project-panel th,.project-panel td{text-align:left;vertical-align:top;padding:6px 4px;border-bottom:1px solid var(--line)}.project-panel .total:last-child{background:#e4f0e9}.project-panel .small{font-size:12px}.project-panel .credit{border-top:2px solid var(--ink);margin-top:16px;padding-top:12px}.project-panel .credit strong{font:30px Georgia,serif}.project-panel .panel-footer p{font-size:11px}.project-panel .goal-title{font-weight:650}.project-panel h1{font-size:49px}'''

def extra_panels_html():
    goals = ''.join(f'<li><span class="goal-title">{a}.</span> {b}</li>' for a, b in GOALS)
    expertise = ''.join(f'<p><b>{a}:</b> {b}</p>' for a, b in EXPERTISE)
    first = f'''<article class="panel project-panel"><div class="topline"><span>Home, in Context</span><span>Audience and design</span></div><h1>Who is this exhibit for?</h1><h2>Intended audience</h2><p>{AUDIENCE} Familiar rooms, short questions, and immediate feedback make the examples approachable.</p><h2>Learning goals</h2><ol>{goals}</ol><h2>Overlap in expertise</h2>{expertise}<p class="small">These areas connect Jude's bioengineering background with his home-sensing research interests.</p><footer class="panel-footer"><p>Learning checks: predict, reveal, compare, and remove wearable clues.</p><p>These are intended outcomes; visitor learning gains have not been measured.</p><p>Jude Welsch / BIOE 120 / Individual project</p></footer></article>'''
    second = f'''<article class="panel project-panel"><div class="topline"><span>Home, in Context</span><span>Proposed next version</span></div><h1>Build the next prototype</h1><p>Add a USB-powered tabletop station so visitors can trigger real motion and door events, then compare them with the fictional wearable examples.</p><table><thead><tr><th>Proposed purchase / allowance</th><th>Qty</th><th>Unit</th><th>Total</th></tr></thead><tbody>{budget_rows(compact=True)}</tbody></table><p class="small">USD. Prices checked {CHECK_DATE}. The contact switch is out of stock; recheck or select a suitable equivalent. The last three items are planning allowances.</p><p class="small">Borrow a laptop and charger. No hardware has been bought or built. A new wearable, paid labor, and research deployment are outside this budget.</p><div class="credit"><strong>Jude Welsch / 100%</strong><p>Bioengineering. Sole student contributor: concept and research connection; interactive program; panels and learning goals; budget and presentation preparation.</p><p class="small">100% of student work, confirmed by Jude. Implementation and writing included AI assistance.</p></div><footer class="panel-footer"><p>Price sources: adafruit.com/products/189, /5400, /375 (linked in the project overview).</p><p>Budget is a proposal. The current interactive program requires no new hardware.</p></footer></article>'''
    return first + second

def add_pdf_pages(canvases, Canvas):
    ink=(.098,.176,.220);teal=(.035,.420,.380);line=(.796,.824,.812)
    def base(label, title):
        c=Canvas();c.rect(0,0,612,792,(.969,.961,.937));c.text(44,34,'HOME, IN CONTEXT',10,'F2');c.text(370,34,label,9);c.line(44,58,568,58)
        y=78
        for t in title:c.text(44,y,t,40,'F3');y+=44
        return c,y+14
    c,y=base('AUDIENCE AND DESIGN',['Who is this','exhibit for?'])
    c.text(44,y,'Intended audience',20,'F3');y+=30
    y=c.paragraph(AUDIENCE+' Familiar rooms, short questions, and immediate feedback make the examples approachable.',44,y,520,13,18)+13
    c.text(44,y,'Learning goals',20,'F3');y+=30
    for i,(a,b) in enumerate(GOALS):
        c.text(44,y,str(i+1),14,'F2',teal)
        y=c.paragraph(a+'. '+b,66,y,500,13,18)+8
    y+=3;c.text(44,y,'Overlap in expertise',20,'F3');y+=30
    for a,b in EXPERTISE:
        c.text(44,y,a,13,'F2');y+=19
        y=c.paragraph(b,44,y,520,12,16)+7
    if y>692:raise ValueError('Audience panel overflow: '+str(y))
    c.line(44,706,568,706)
    c.paragraph("Connects Jude's bioengineering background with his home-sensing research interests.",44,718,520,9,13)
    c.text(44,748,'Intended outcomes; no measured learning gains. Jude Welsch / BIOE 120.',9)
    canvases.append(c)
    c,y=base('PROPOSED NEXT VERSION',['Build the','next prototype'])
    y=c.paragraph('Add a USB-powered tabletop station so visitors can trigger real motion and door events, then compare them with fictional wearable examples.',44,y,520,13,18)+13
    c.rect(44,y,524,25,(.894,.941,.914));c.text(50,y+5,'Proposed purchase / allowance',10,'F2');c.text(386,y+5,'Qty',10,'F2');c.text(429,y+5,'Unit',10,'F2');c.text(502,y+5,'Total',10,'F2');y+=28
    names=['PIR motion sensors','ESP32 Feather V2, PCB antenna','Magnetic door-contact switch','Breadboard, wires, USB power/cable','Mounting materials and enclosure','Printing and exhibit materials']
    for i,(_,q,cost,_,_) in enumerate(BUDGET):
        c.text(50,y,names[i],11);c.text(392,y,str(q),11);c.text(429,y,money(cost),11);c.text(502,y,money(q*cost),11);y+=24;c.line(44,y-4,568,y-4)
    for label,amount in [('Subtotal',SUBTOTAL),('Tax / shipping allowance, 20%',CONTINGENCY),('Estimated total',TOTAL),('Proposed budget request',REQUEST)]:
        if label=='Proposed budget request':c.rect(44,y-3,524,25,(.894,.941,.914))
        c.text(50,y,label,11,'F2');c.text(493,y,money(amount),11,'F2');y+=24
    y+=4
    y=c.paragraph('USD. Prices checked '+CHECK_DATE+'. Contact switch out of stock; recheck or select a suitable equivalent. The last three items are planning allowances.',44,y,520,9,12)+8
    y=c.paragraph('Borrow a laptop and charger. No hardware bought or built. A new wearable, paid labor, and research deployment are outside this budget.',44,y,520,9,12)+13
    c.line(44,y,568,y,ink,1.5);y+=12
    c.text(44,y,'Jude Welsch / 100%',25,'F3',teal);y+=34
    y=c.paragraph('Bioengineering. Sole student contributor: concept and research connection; interactive program; panels and learning goals; budget and presentation preparation.',44,y,520,11,15)+8
    y=c.paragraph('100% of student work, confirmed by Jude. Implementation and writing included AI assistance.',44,y,520,9,12)
    if y>716:raise ValueError('Budget panel overflow: '+str(y))
    c.line(44,730,568,730)
    c.text(44,742,'Price sources: adafruit.com/product/189, /5400, /375. Proposed budget, not purchases.',8)
    c.text(44,755,'The current interactive program requires no new hardware.',8)
    canvases.append(c)
