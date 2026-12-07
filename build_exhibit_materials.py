#!/usr/bin/env python3
"""Build printable HTML and vector PDF panels using Python's standard library.

Reads the same PANEL_COPY used by the app. No packages or network needed.
Usage: python3 build_exhibit_materials.py [output.pdf] [preview_directory]
The browser exhibit does not need Python or this script to run.
"""
import ast
import html
import re
import sys
from pathlib import Path
from project_materials import EXTRA_CSS, extra_panels_html, render_overview, add_pdf_pages

ROOT = Path(__file__).resolve().parent
source = (ROOT / 'index.html').read_text()
raw = re.search(r'const PANEL_COPY=(\[.*?\n\]);', source, re.S).group(1)
raw = re.sub(r'([\{,])(\s*)(title|text):', r'\1\2"\3":', raw)
PANELS = ast.literal_eval(raw)
RESEARCH = 'Inspired by a student research interest in combining home sensing and wearable information to understand daily activity.'
REFERENCES = [
    '[1] Cook et al. (2013). CASAS: A Smart Home in a Box. DOI: 10.1109/MC.2012.328.',
    '[2] Shcherbina et al. (2017). Wrist-worn measurement accuracy. DOI: 10.3390/jpm7020003.'
]

diagrams = [
    '''<div class="diagram home-diagram"><div class="house-icon" aria-hidden="true"><svg viewBox="0 0 200 140"><path d="M20 65L100 10 180 65M40 52v75h120V52M85 127V88h30v39" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="65" cy="77" r="7"/><circle cx="140" cy="90" r="7"/></svg></div><div><b>Door opened</b><span>A contact event</span><b>Motion detected</b><span>A clue in a room</span></div></div>''',
    '''<div class="diagram"><div class="sources-row"><div><b>Home sensors</b><span>Timed events + room context</span></div><div><b>Wearable</b><span>Earlier steps + heart-rate estimates</span></div></div><div class="join" aria-hidden="true"></div><div class="combined"><b>Combine the clues</b><span>A comparison + a question about what remains unknown</span></div></div>''',
    '''<div class="diagram distinctions"><div><b>Recorded</b><span>Motion event<br>Wearable estimate</span></div><div><b>Supported</b><span>A limited<br>comparison</span></div><div><b>Still unknown</b><span>Intentions<br>Exact causes</span></div></div>'''
]
fallback = '''<section class="fallback"><h2>If the laptop is unavailable</h2><p>Cover the wearable column, invite a prediction, then reveal it. All numbers below are fictional teaching examples.</p><table><thead><tr><th>Investigation</th><th>Same home clues</th><th>Wearable reveal</th></tr></thead><tbody><tr><td>A quiet evening</td><td>Door opens/closes; hallway and living-room motion; no additional motion events after 18:01:20 through 18:10.</td><td>Earlier steps: Day A 1,800; Day B 12,800. A quiet evening alone does not describe the whole day.</td></tr><tr><td>The same walk</td><td>Living room → hallway → kitchen → hallway → living room. Same scripted route and timing.</td><td>Means of six estimates: Day A 90 bpm; Day B 118 bpm. Difference 28 bpm; cause unknown.</td></tr></tbody></table><p>Ask: “What conclusion disappears if the wearable column is not shared?”</p><p>Full citations and a presenter script are in EXHIBIT_GUIDE.md.</p></section>'''

stylesheet = '''
:root{--ink:#192d38;--teal:#096b61;--line:#cbd2cf;--paper:#f7f5ef}*{box-sizing:border-box}body{margin:0;background:#e4e8e2;color:var(--ink);font:20px/1.48 -apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}a{color:var(--teal)}.toolbar{max-width:816px;margin:20px auto;display:flex;align-items:center;gap:20px;flex-wrap:wrap;padding:0 18px;font-size:16px}.toolbar button{padding:12px 20px;border:0;border-radius:7px;background:var(--teal);color:white;font:inherit;cursor:pointer}.panel{width:8.5in;height:11in;margin:24px auto;background:var(--paper);padding:.58in .62in;position:relative;display:flex;flex-direction:column;box-shadow:0 4px 22px #192d3818}.topline{font-size:12px;text-transform:uppercase;letter-spacing:.13em;padding-bottom:14px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between}h1{font:56px/1.03 Georgia,serif;letter-spacing:-.04em;margin:23px 0 20px;max-width:620px}.body p{margin:0 0 14px}.diagram{margin:4px 0 22px;font-size:16px}.diagram b,.diagram span{display:block}.diagram span{margin-top:5px}.home-diagram{display:flex;align-items:center;gap:30px;background:#e4f0e9;padding:15px 23px;border-radius:8px}.house-icon{width:185px;color:var(--teal);flex-shrink:0}.house-icon svg{width:100%;display:block}.home-diagram b:not(:first-child){margin-top:16px}.sources-row{display:grid;grid-template-columns:1fr 1fr;gap:15px}.sources-row div{background:#e4f0e9;padding:14px;border:1px solid #b6c7bc;border-radius:6px}.sources-row div:last-child{background:#eee7f6;border-color:#c6b5d8}.join{height:18px;border-left:2px solid var(--ink);width:1px;margin:auto}.combined{border:1px solid var(--ink);border-radius:6px;padding:12px 14px}.distinctions{display:grid;grid-template-columns:1fr 1fr 1fr;border-top:2px solid var(--ink);border-bottom:1px solid var(--line)}.distinctions div{padding:18px 10px}.distinctions div+div{border-left:1px solid var(--line)}.distinctions b{font-size:16px}.distinctions span{font-size:15px}.panel-footer{margin-top:auto;padding-top:12px;border-top:1px solid var(--line);font-size:11px;line-height:1.4}.panel-footer p{margin:5px 0}.research{font-size:12px}.fictional{font-weight:650}.fallback{max-width:816px;margin:30px auto;padding:25px;background:white;font-size:17px}.fallback h2{font:32px Georgia,serif}.fallback table{width:100%;border-collapse:collapse;font-size:15px}.fallback td,.fallback th{padding:12px;border:1px solid var(--line);text-align:left;vertical-align:top}.fallback th{background:#e4f0e9}button:focus-visible,a:focus-visible{outline:3px solid #b76c13;outline-offset:4px}@page{size:letter portrait;margin:0}@media print{body{background:white}.toolbar,.fallback{display:none!important}.panel{margin:0;box-shadow:none;break-after:page;page-break-after:always;print-color-adjust:exact;-webkit-print-color-adjust:exact}.panel:last-of-type{break-after:auto;page-break-after:auto}}@media screen and (max-width:850px){.panel{width:calc(100% - 24px);height:auto;min-height:0;padding:28px;margin:18px 12px}h1{font-size:43px}.body{font-size:18px}.panel-footer{margin-top:20px}.house-icon{width:120px}.home-diagram{padding:15px;gap:12px}.fallback{margin:15px 12px;padding:18px}.fallback table{font-size:13px}.fallback td,.fallback th{padding:7px}.sources-row{grid-template-columns:1fr}.distinctions{grid-template-columns:1fr}.distinctions div+div{border-left:0;border-top:1px solid var(--line)}}
'''
stylesheet += EXTRA_CSS
sections = []
for i, panel in enumerate(PANELS):
    sections.append('<article class="panel"><div class="topline"><span>Home, in Context</span><span>A bioengineering exhibit</span></div>'
                    + '<h1>' + html.escape(panel['title']) + '</h1>' + diagrams[i]
                    + '<div class="body">' + ''.join('<p>' + html.escape(p) + '</p>' for p in panel['text']) + '</div>'
                    + '<footer class="panel-footer"><p class="research">' + RESEARCH + '</p><p class="fictional">Simulated demonstration - fictional data</p>'
                    + ''.join('<p>' + r + '</p>' for r in REFERENCES) + '</footer></article>')
sections.append(extra_panels_html())
(ROOT / 'project.html').write_text(render_overview())
html_file = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Home, in Context - Exhibit panels</title><style>' + stylesheet + '</style></head><body><nav class="toolbar"><button onclick="window.print()">Print five panels</button><a href="index.html">Open the investigation</a><a href="project.html">Project overview</a><span>US Letter · portrait · 100% scale · headers/footers off</span></nav><main>' + ''.join(sections) + '</main>' + fallback + '</body></html>'
(ROOT / 'exhibit.html').write_text(html_file)

# Minimal vector PDF writer: built-in PDF fonts, lines, boxes and text only.
INK = (0.098, 0.176, 0.220)
TEAL = (0.035, 0.420, 0.380)
MINT = (0.894, 0.941, 0.914)
LILAC = (0.933, 0.906, 0.965)
LINE = (0.796, 0.824, 0.812)

def pdf_escape(text):
    text = text.replace('→', 'to').replace('–', '-').replace('—', '-')
    data = text.encode('cp1252', 'replace')
    return b''.join(('\\%03o' % b).encode() if b > 126 else (b'\\' + bytes([b]) if b in (40, 41, 92) else bytes([b])) for b in data).decode('ascii')

def text_width(text, size):
    # Conservative Helvetica widths, with extra room around long words.
    units = 0
    for ch in text:
        if ch in ' .,;:!|ilIt\'`': units += .28
        elif ch in 'mwMW@%&': units += .84
        elif ch.isupper(): units += .68
        else: units += .53
    return units * size

class Canvas:
    def __init__(self): self.ops = []
    def rect(self, x, top, width, height, fill, stroke=None):
        self.ops.append('q %s rg %s %s %s %s re f Q' % (' '.join(map(str, fill)), x, 792-top-height, width, height))
        if stroke: self.ops.append('q %s RG .8 w %s %s %s %s re S Q' % (' '.join(map(str, stroke)), x, 792-top-height, width, height))
    def line(self, x, top, x2, top2, color=LINE, width=.8):
        self.ops.append('q %s RG %s w %s %s m %s %s l S Q' % (' '.join(map(str,color)), width,x,792-top,x2,792-top2))
    def text(self, x, top, value, size=15, font='F1', color=INK):
        self.ops.append('BT /%s %s Tf %s rg 1 0 0 1 %s %s Tm (%s) Tj ET' % (font,size,' '.join(map(str,color)),x,792-top-size,pdf_escape(value)))
    def paragraph(self, value, x, top, width, size=15, leading=21, font='F1', color=INK):
        lines=[]; line=''
        for word in value.split():
            trial=(line+' '+word).strip()
            if line and text_width(trial,size)>width: lines.append(line);line=word
            else: line=trial
        if line: lines.append(line)
        for line in lines: self.text(x,top,line,size,font,color);top+=leading
        return top

titles = [['What can a home','tell us?'],['Follow the clues'],['More context,','better questions']]
canvases=[]
for i, panel in enumerate(PANELS):
    c=Canvas();c.rect(0,0,612,792,(.969,.961,.937))
    c.text(44,34,'HOME, IN CONTEXT',10,'F2');c.text(390,34,'A BIOENGINEERING EXHIBIT',9,'F1');c.line(44,58,568,58)
    top=78
    for title in titles[i]: c.text(44,top,title,43,'F3');top+=47
    top+=18
    if i==0:
        c.rect(44,top,524,128,MINT)
        # A simple labeled house, not a depiction of a tracked resident.
        for a,b,d,e in [(70,top+57,125,top+17),(125,top+17,180,top+57),(84,top+47,84,top+108),(84,top+108,166,top+108),(166,top+108,166,top+47),(114,top+108,114,top+77),(114,top+77,139,top+77),(139,top+77,139,top+108)]:c.line(a,b,d,e,TEAL,3)
        c.text(220,top+23,'Door opened',18,'F2',TEAL);c.text(220,top+48,'A contact event',14)
        c.text(220,top+75,'Motion detected',18,'F2',TEAL);c.text(220,top+100,'A clue in a room',14)
        top+=148
    elif i==1:
        c.rect(44,top,252,76,MINT,LINE);c.rect(312,top,256,76,LILAC,LINE)
        c.text(60,top+13,'Home sensors',18,'F2');c.text(60,top+42,'Timed events + room context',13)
        c.text(328,top+13,'Wearable',18,'F2');c.text(328,top+42,'Earlier steps + heart-rate estimates',12)
        c.line(306,top+76,306,top+96,INK,1.5)
        c.rect(44,top+96,524,64,(.969,.961,.937),INK);c.text(60,top+106,'Combine the clues',17,'F2');c.text(60,top+132,'A comparison + a question about what remains unknown',13)
        top+=183
    else:
        c.line(44,top,568,top,INK,2)
        for j,(heading,first,second) in enumerate([('Recorded','Motion event','Wearable estimate'),('Supported','A limited','comparison'),('Still unknown','Intentions','Exact causes')]):
            x=44+j*175
            c.text(x+8,top+17,heading,16,'F2');c.text(x+8,top+46,first,14);c.text(x+8,top+66,second,14)
            if j:c.line(x,top,x,top+96)
        c.line(44,top+96,568,top+96);top+=120
    for p in panel['text']:
        top=c.paragraph(p,44,top,516,size=15,leading=21)+13
    if top>660: raise ValueError('Body exceeds safe footer area on panel %s: %s' % (i+1,top))
    c.line(44,678,568,678)
    c.paragraph(RESEARCH,44,689,524,size=9.5,leading=13)
    c.text(44,719,'Simulated demonstration - fictional data',9,'F2')
    c.text(44,737,REFERENCES[0],8)
    c.text(44,750,REFERENCES[1],8)
    canvases.append(c)

def write_pdf(path, pages):
    objects=[None,b'<< /Type /Catalog /Pages 2 0 R >>',None,
             b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>',
             b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>',
             b'<< /Type /Font /Subtype /Type1 /BaseFont /Times-Roman /Encoding /WinAnsiEncoding >>']
    kids=[]
    for canvas in pages:
        page_id=len(objects);stream_id=page_id+1;kids.append('%s 0 R'%page_id)
        objects.append(('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents %s 0 R >>'%stream_id).encode())
        stream='\n'.join(canvas.ops).encode('ascii')
        objects.append(('<< /Length %s >>\nstream\n'%len(stream)).encode()+stream+b'\nendstream')
    objects[2]=('<< /Type /Pages /Count %s /Kids [%s] >>'%(len(kids),' '.join(kids))).encode()
    result=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n');offsets=[0]
    for i,obj in enumerate(objects[1:],1):
        offsets.append(len(result));result+=('%s 0 obj\n'%i).encode()+obj+b'\nendobj\n'
    start=len(result);result+=('xref\n0 %s\n0000000000 65535 f \n'%len(objects)).encode()
    for offset in offsets[1:]:result+=('%010d 00000 n \n'%offset).encode()
    result+=('trailer\n<< /Size %s /Root 1 0 R >>\nstartxref\n%s\n%%%%EOF\n'%(len(objects),start)).encode()
    path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(result)

add_pdf_pages(canvases, Canvas)

pdf_path=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'exhibit_panels.pdf'
write_pdf(pdf_path,canvases)
if len(sys.argv)>2:
    previews=Path(sys.argv[2]);previews.mkdir(parents=True,exist_ok=True)
    for i,c in enumerate(canvases):write_pdf(previews/('panel_%s.pdf'%(i+1)),[c])
print('Created printable HTML and %s (%s pages).'%(pdf_path,len(canvases)))
for i,p in enumerate(PANELS):print('Panel %s body: %s words'%(i+1,len(' '.join(p['text']).split())))
