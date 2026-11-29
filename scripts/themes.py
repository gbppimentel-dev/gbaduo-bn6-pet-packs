"""Edition-wide color roles. UI geometry and original game pixels are shared."""
# Edition hue anchors come from the two local ROM title captures:
# Gregar: 10287B / 2059D5 / 2969EE / 3171FF. Falzar: FF0018 / EE0010.
# Reading surfaces and darker text-bearing variants preserve readability.
PALETTES={
 'Gregar':dict(shell='#10287b',ground='#dce7fb',circuit='#c9d8f3',circuitHi='#9db8e7',card='#f5f7fc',cardAlt='#e4ecfa',raised='#c6d7f2',edge='#8ba7cf',edgeHi='#2969ee',ink='#173562',muted='#405b83',soft='#536b90',heading='#123c8a',accent='#ffd642',accentInk='#172849',button='#edf3ff',buttonEdge='#3d6cb1',primary='#ffd642',primaryInk='#172849',brief='#fff8df',briefEdge='#e5b72e',heroA='#2059d5',heroB='#10287b',heroInk='#fff9e8',heroMuted='#e4edff',location='#2059d5',locationEdge='#3171ff',well='#16377a',formCard='#ccdafa',field='#102459',warn='#ffe7d7',warnInk='#673b32',warnHeading='#a83e31',success='#e0f8e8',successInk='#214f3a',badge='#fff0b4',badgeInk='#6b4a10'),
 'Falzar':dict(shell='#b00018',ground='#e9e8ed',circuit='#dad6df',circuitHi='#b9aab8',card='#fbfafc',cardAlt='#eeeaf0',raised='#d8d3df',edge='#b8a2af',edgeHi='#ee0010',ink='#452c40',muted='#675265',soft='#79657b',heading='#7a1930',accent='#ffbd3b',accentInk='#471a2c',button='#f7f2f8',buttonEdge='#a54b64',primary='#ffbd3b',primaryInk='#471a2c',brief='#fff6e7',briefEdge='#df8b27',heroA='#b81024',heroB='#680817',heroInk='#fff8ec',heroMuted='#fff0e5',location='#a81024',locationEdge='#ff0018',well='#4b244d',formCard='#ded9ea',field='#29142d',warn='#ffe7d7',warnInk='#673b32',warnHeading='#a83e31',success='#e0f8e8',successInk='#214f3a',badge='#ffe5ad',badgeInk='#743111')}
def stylesheet(version):
 p=PALETTES[version]
 values=';'.join('--'+k+':'+v for k,v in p.items())
 return '.screen {'+values+';}\n'+OVERRIDES
OVERRIDES='''
/* Full edition theme: Gregar cobalt / Falzar scarlet. Layout and game art stay intact. */
.screen { background:var(--shell); color:var(--ink); }
.screen .content, .screen .waiting { background-color:var(--ground); border-color:var(--edgeHi); }
.screen .header .eyebrow { color:var(--heroMuted); }
.screen .brand { color:var(--heroInk); }
.screen .version-identity { background:var(--heroB); border-color:var(--edgeHi); }
.screen .edition { background:var(--accent); border-left-color:var(--heroInk); color:var(--accentInk); }
.screen .location-row { background:var(--location); border-color:var(--locationEdge); }
.screen .location { color:var(--heroInk); }
.screen .connection { color:var(--heroMuted); }
.screen .page-heading { border-color:var(--edgeHi); }
.screen .section, .screen .detail-title { color:var(--heading); }
.screen .eyebrow, .screen .panel > .eyebrow { color:var(--heading); }
.screen .muted, .screen .page-heading .muted, .screen .note, .screen .micro, .screen .mono { color:var(--muted); }
.screen .objective { color:var(--ink); }
.screen .panel { background:var(--card); border-color:var(--edge); border-top-color:var(--edgeHi); }
.screen .summary, .screen .hp-small, .screen .stat-value, .screen .code-string { color:var(--heading); }
.screen .data-row, .screen .chip-row, .screen .offer-row { background:var(--card); border-color:var(--edge); }
.screen .data-row:nth-child(even), .screen .chip-row:nth-child(even), .screen .offer-row:nth-child(even) { background:var(--cardAlt); }
.screen .row-label, .screen .chip-name, .screen .offer-name { color:var(--ink); }
.screen .row-value, .screen .chip-power { color:var(--heading); }
.screen .slot, .screen .tiny-status, .screen .offer-note { color:var(--muted); }
.screen .chip-code { background:var(--accent); color:var(--accentInk); }
.screen .button, .screen .small-button { background:var(--button); border-color:var(--edge); border-bottom-color:var(--buttonEdge); }
.screen .button > .label, .screen .small-button > .label { color:var(--ink); }
.screen .small-button.is-selected { background:var(--primary); border-bottom-color:var(--edgeHi); }
.screen .small-button.is-selected > .label { color:var(--primaryInk); }
.screen .pager { background:var(--raised); }
.screen .pager .muted { color:var(--ink); }
.screen .app-tile { background:var(--card); border-color:var(--edge); border-bottom-color:var(--buttonEdge); }
.screen .app-name { color:var(--ink); }
.screen .app-caption, .screen .app-index { color:var(--muted); }
.screen .app-tile:first-child { background:var(--primary); border-bottom-color:var(--edgeHi); }
.screen .app-tile:first-child .app-name, .screen .app-tile:first-child .app-caption, .screen .app-tile:first-child .app-index { color:var(--primaryInk); }
.screen .icon-well { background:var(--well); border-color:var(--edgeHi); }
.screen .nav { background:var(--card); border-bottom-color:var(--buttonEdge); }
.screen .nav-label { color:var(--ink); }
.screen .nav-number { color:var(--muted); }
.screen .nav.selected { background:var(--accent); border-bottom-color:var(--heroMuted); }
.screen .nav.selected .nav-label, .screen .nav.selected .nav-number { color:var(--accentInk); }
.screen .context-label { color:var(--heading); }
.screen .now-hero, .screen .beast-showcase, .screen .combat-health, .screen .chip-showcase { background:linear-gradient(100deg,var(--heroA),var(--heroB)); border-left-color:var(--accent); }
.screen .now-navi, .screen .beast-showcase-name, .screen .chip-showcase .detail-title, .screen .combat-health .hp-small { color:var(--heroInk); }
.screen .now-hp, .screen .now-percent { color:var(--heroInk); }
.screen .now-hp-max, .screen .now-hp-label, .screen .beast-showcase-subtitle, .screen .chip-showcase .note, .screen .chip-showcase .micro, .screen .chip-showcase .eyebrow, .screen .combat-health .eyebrow { color:var(--heroMuted); }
.screen .now-portrait-well { background:var(--well); border-color:var(--edgeHi); }
.screen .now-brief, .screen .briefing { background:var(--brief); border-color:var(--edge); border-left-color:var(--briefEdge); }
.screen .now-title, .screen .briefing .eyebrow { color:var(--heading); }
.screen .now-subtitle, .screen .now-folder-summary { color:var(--muted); }
.screen .now-objective { color:var(--ink); }
.screen .brief-portrait { border-color:var(--edgeHi); background:var(--well); }
.screen .context-command { background:var(--card); border-color:var(--edge); border-bottom-color:var(--buttonEdge); }
.screen .context-command-name { color:var(--ink); }
.screen .context-command-caption { color:var(--muted); }
.screen .context-command.primary { background:var(--primary); border-bottom-color:var(--edgeHi); }
.screen .context-command.primary .context-command-name, .screen .context-command.primary .context-command-caption { color:var(--primaryInk); }
.screen .now-wallet, .screen .wallet-line { color:var(--heading); }
.screen .now-recap { background:var(--card); border-top-color:var(--edgeHi); }
.screen .recap-stat { background:var(--raised); }
.screen .recap-value { color:var(--heading); }
.screen .form-strip { background:var(--raised); }
.screen .form-name { color:var(--ink); }
.screen .beast-counter { color:var(--muted); }
.screen .field-frame { background:var(--field); border-color:var(--edgeHi); }
.screen .field-caption { color:var(--heroMuted); }
.screen .battle-grid { background:var(--field); }
.screen .cross-card { background:var(--formCard); border-color:var(--edge); border-bottom-color:var(--edgeHi); }
.screen .cross-name { color:var(--ink); }
.screen .cross-state { color:var(--muted); }
.screen .cross-card.locked { opacity:.65; }
.screen .offer-price, .screen .page-shops .row-value { background:var(--badge); color:var(--badgeInk); }
.screen .ncp-grid { background:var(--field); border-color:var(--edgeHi); }
.screen .cust-workspace .data-row, .screen .page-shops .data-row, .screen .page-requests .data-row { border-left-color:var(--edgeHi); }
.screen .hp-bar { background:var(--field); border-color:var(--edgeHi); }
.screen .chip-art { background:var(--raised); border-color:var(--edgeHi); }
/* Status semantics remain distinct from edition identity. */
.screen .now-hero.danger { background:var(--warn); border-left-color:var(--warnHeading); }
.screen .now-hero.danger .now-navi, .screen .now-hero.danger .now-hp, .screen .now-hero.danger .now-hp-max, .screen .now-hero.danger .now-percent, .screen .now-hero.danger .now-hp-label { color:var(--warnInk); }
.screen .now-brief.danger { background:var(--warn); border-left-color:var(--warnHeading); }
.screen .now-brief.danger .now-title { color:var(--warnHeading); }
.screen .now-brief.danger .now-subtitle, .screen .now-brief.danger .now-objective { color:var(--warnInk); }
.screen .now-brief.report-ready { background:var(--success); border-left-color:#4daf7d; }
.screen .now-brief.report-ready .now-title, .screen .now-brief.report-ready .now-subtitle, .screen .now-brief.report-ready .now-objective { color:var(--successInk); }
'''
OVERRIDES+='''
.screen .cross-card.locked { opacity:1; }
.screen .cross-card.locked .cross-icon { opacity:.5; }
.screen button:pressed, .screen .app-tile:pressed, .screen .context-command:pressed, .screen .nav:pressed { border-color:var(--accent); }
'''
OVERRIDES+='''
.screen .now-hero { border-bottom-color:var(--shell); }
'''
OVERRIDES+='''
/* Boot screen: a ROM-backed Navi chamber and honest connection diagnostics. */
.screen .waiting.link-screen { padding:10px; gap:8px; justify-content:flex-start; min-height:0; border:2px solid var(--edgeHi); background-image:url("assets/substrate.png"); background-size:cover; }
.link-topline { align-items:center; justify-content:space-between; flex-shrink:0; }
.link-kicker { font-size:7px; letter-spacing:1.1px; font-weight:700; color:var(--heading); }
.link-hero { flex:1; min-height:178px; gap:13px; align-items:stretch; }
.link-art { width:163px; flex-shrink:0; background:var(--heroB); border:2px solid var(--edgeHi); border-bottom:5px solid var(--accent); padding:7px; gap:4px; }
.link-art-top { align-items:center; justify-content:space-between; border-bottom:1px solid var(--edgeHi); padding-bottom:4px; }
.link-micro { color:var(--heroMuted); font-size:7px; letter-spacing:1px; }
.link-port { color:var(--accent); font-family:"PET Pixel"; font-size:18px; }
.link-chamber { flex:1; min-height:100px; justify-content:center; align-items:center; background:var(--heroA); border-left:3px solid var(--edgeHi); border-right:3px solid var(--edgeHi); }
.link-mega { width:94px; height:116px; object-fit:contain; image-rendering:pixelated; }
.link-unknown { font-family:"PET Pixel"; font-size:90px; color:var(--accent); }
.link-art-label { align-items:center; justify-content:center; gap:5px; padding-top:3px; }
.link-mini { width:18px; height:21px; object-fit:contain; image-rendering:pixelated; }
.link-callsign { color:var(--heroInk); font-family:"PET Pixel"; font-size:15px; }
.link-copy { flex:1; min-width:0; gap:5px; justify-content:center; }
.link-title { font-family:"PET Pixel"; font-size:49px; line-height:1; color:var(--heading); letter-spacing:1px; }
.link-subtitle { color:var(--ink); font-size:11px; font-weight:700; line-height:1.35; }
.link-signal { display:grid; grid-template-columns:repeat(8,1fr); gap:3px; margin-top:8px; height:15px; flex-shrink:0; }
.link-segment { background:var(--raised); border:1px solid var(--edge); height:15px; }
.link-segment.lit { background:var(--accent); border-color:var(--briefEdge); }
.link-signal-label { color:var(--heading); font-size:7px; letter-spacing:.7px; font-weight:700; }
.link-instruction { color:var(--ink); font-size:12px; line-height:1.45; margin-top:6px; }
.link-checks { flex-shrink:0; gap:1px; background:var(--edge); border:1px solid var(--edge); }
.link-check { background:var(--card); align-items:center; padding:6px 9px; gap:9px; }
.link-step { color:var(--heading); font-family:"PET Pixel"; font-size:23px; width:25px; }
.link-check-name { color:var(--ink); font-size:10px; font-weight:700; }
.link-check-detail { color:var(--muted); font-size:8px; line-height:1.4; }
.link-result { color:var(--accentInk); background:var(--accent); font-family:"PET Pixel"; font-size:17px; padding:3px 9px; }
.link-pending { color:var(--heading); font-family:"PET Pixel"; font-size:17px; padding:3px 0; }
.link-footer { flex-shrink:0; align-items:center; gap:9px; background:linear-gradient(100deg,var(--heroA),var(--heroB)); padding:5px 9px; border-left:3px solid var(--accent); }
.link-beast { width:40px; height:36px; object-fit:contain; image-rendering:pixelated; }
.link-footer-name { color:var(--accent); font-family:"PET Pixel"; font-size:16px; }
.link-footer-note { color:var(--heroMuted); font-size:8px; line-height:1.4; }
.link-screen.mismatch .link-result { background:var(--warn); color:var(--warnInk); }
'''
OVERRIDES+='''
/* Version identity is an emblem; health art describes the current playable form. */
.screen .edition-icon-well { width:30px; height:28px; background:var(--heroB); border:0; }
.screen .edition-icon { width:24px; height:24px; }
.hero-form-status { width:68px; align-items:center; justify-content:center; gap:2px; flex-shrink:0; }
.hero-form-kicker { font-size:6px; letter-spacing:.7px; color:var(--heroMuted); }
.hero-form-label { font-family:"PET Pixel"; font-size:14px; color:var(--accent); text-align:center; }
.screen .hero-form-status .hero-form-art { width:52px; height:48px; }
.screen .now-hero.compact .hero-form-status .hero-form-art { width:42px; height:31px; }
.screen .now-hero.danger .hero-form-kicker, .screen .now-hero.danger .hero-form-label { color:var(--warnInk); }
'''
OVERRIDES+='''
/* Front-facing edition crests sit directly on the PET shell, without a badge box. */
.screen .version-identity { background:transparent; border:0; padding:0 4px; gap:6px; }
.screen .version-identity .edition { background:transparent; border:0; color:var(--accent); padding:0; font-size:20px; }
.screen .edition-icon-well { width:32px; height:32px; background:transparent; border:0; }
.screen .edition-icon { width:30px; height:30px; }
'''
OVERRIDES+='''
/* A quiet silver PET header: edition color is carried by the name, not a large fill. */
.screen .header { background:#eef2f7; padding:3px 6px 5px; border:0; }
.screen .header .brand { color:#173562; }
.screen .header .eyebrow { color:#53677f; }
.screen .version-identity .edition { color:var(--heading); }
'''
OVERRIDES+='''
/* A snug, quiet housing for the edition crest and name. */
.screen .version-identity { background:#e4eaf2; border:1px solid #c8d2df; padding:2px 5px; gap:4px; }
.screen .version-identity .edition { font-size:18px; }
.screen .edition-icon-well { width:25px; height:25px; background:transparent; border:0; }
.screen .edition-icon { width:24px; height:24px; }
'''
