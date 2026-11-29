"""Pack-native layout only: no external application or device UI involved."""
from copy import deepcopy
import re
def subtitle(s):
 if "{" in s:return s
 return s.title().replace("Pet", "PET").replace("Usa", "USA").replace("Hp", "HP").replace("P.a.", "P.A.")
def text(s,cl='',**kw):return dict(type='text',text=s,**({'class':cl} if cl else {}),**kw)
def box(*children,cl='',typ='column',**kw):return dict(type=typ,children=list(children),**({'class':cl} if cl else {}),**kw)
def icon(src,cl):return box(dict(type='image',src=src,**{'class':'centered-icon '+cl}),cl='icon-well '+cl+'-well')
def nav(label,page,cl='button'):return dict(type='button',text=label,onClick={'navigate':page},**{'class':cl})
def choose(label,key,value):
 values={key:value}
 if key in ['libMode','libKind','libCode','libLetter','shopMode']:values['libPage']=0
 if key=='shopMode':values['shopPage']=0
 if key=='fusionMode':return dict(type='button',text=label,onClick={'set':values},classIf={'is-selected':'$fusionIs'+('Beast' if value=='beast' else 'Cross')},**{'class':'small-button'})
 return dict(type='button',text=label,onClick={'set':values},**{'class':'small-button'})
def action(label,name,args=None):return dict(type='button',text=label,onClick={'call':name,'args':args or []},**{'class':'small-button'})
def title(s,sub=''):return box(text(s,'section'),*([text(subtitle(sub),'muted')] if sub else []),cl='page-heading')
def panel(label,*children):return box(text(label,'eyebrow'),*children,cl='panel')
def kv(items,empty='Nothing to show'):
 return dict(type='list',items='$'+items,empty=empty,template=box(box(text('{label}','row-label'),text('{value}','row-value'),typ='row',cl='key-row'),text('{note}','muted'),cl='data-row'),**{'class':'data-list'})
def listing(items,template,empty='Nothing to show',cl='data-list'):
 return dict(type='list',items='$'+items,empty=empty,template=template,**{'class':cl})
def pager(key,label):return box(action('‹ PREV','bump',[key,-1]),text('{'+label+'}','muted'),action('NEXT ›','bump',[key,1]),typ='row',cl='pager')
def page(name,*children,scroll=True):return dict(name=name,child=box(*children,cl='page page-'+name+(' scroll-page' if scroll else '')))
def chiprow(folder=False):
 return box(text('{slotLabel}' if folder else '{number}','slot'),dict(type='image',src='$icon',**{'class':'chip-icon'}),
  box(text('{name}','chip-name'),text('{marker}' if folder else '{note}','muted'),cl='grow'),text('{code}' if folder else '{value}','chip-code' if folder else 'tiny-status'),text('{powerText}','chip-power'),
  typ='row',cl='chip-row',onClick=[{'set':{'chip':'{id}','chipCode':'{code}'}},{'navigate':'chip'}])
def layout(version):
 mission=page('mission',title('MISSION CONTROL','Your next move, from your Navi.'),panel('{chapterLabel}',text('{objective}','objective'),text('{hintConfidence}','micro')),
  box(nav('REQUEST BOARD','requests'),nav('FLAGS USED','flags'),typ='row',cl='toolbar'),text('CURRENT REQUESTS','eyebrow'),
  listing('activeRequests',box(text('{name}','row-label'),text('{value}','row-value'),text('{note}','muted'),cl='data-row',onClick=[{'set':{'request':'{id}'}},{'navigate':'request'}]),'No active request.'),
  panel('STORY STATE',text('{chapterCode}','mono'),kv('hintTrace','No flag branch was needed for this hint.')))
 requests=page('requests',title('REQUEST BBS','{requestSummary}'),box(action('REVEAL / HIDE UNPOSTED','toggle',['showLocked']),typ='row',cl='toolbar'),text('{requestVisibility}','micro'),
  listing('requests',box(text('{name}','row-label'),box(text('{value}','row-value'),text('{note}','muted'),typ='row',cl='key-row'),cl='data-row',onClick=[{'set':{'request':'{id}'}},{'navigate':'request'}]),'No posted requests yet. The request board unlocks as the story advances.'))
 request=page('request',nav('‹ REQUEST BOARD','requests'),title('{requestDetail.name}','{requestDetail.value}'),panel('REQUEST BRIEF',text('{requestDetail.description}','objective'),text('{requestDetail.textStatus}','micro')),panel('LIVE QUEST FLAGS',text('{requestDetail.flags}','mono')),text('REPORT BACK means the game’s objective-complete flag is set. The original request text gives the client and task.','muted'))
 folder=page('folder',title('CHIP FOLDER','{folderViewLabel}'),box(*[choose(str(i+1),'folder',i) for i in range(3)],nav('ANALYZE','analysis'),typ='row',cl='toolbar'),text('{folderNote}','micro'),listing('folder',chiprow(True),'Folder unavailable or not unlocked.'),scroll=False)
 analysis=page('analysis',title('FOLDER LAB','Analyzes the selected folder without changing it.'),box(*[choose('FOLDER '+str(i+1),'folder',i) for i in range(3)],typ='row',cl='toolbar'),
  panel('COMPOSITION',text('{analysis.total} chips · {analysis.codes} letters · {analysis.stars} wildcards','summary'),text('Standard {analysis.standard} / Mega {analysis.mega} of {analysis.megaLimit} / Giga {analysis.giga} of {analysis.gigaLimit}','note'),text('Total MB {analysis.totalMB} · mean printed damage {analysis.avgDamage}','muted')),
  kv('folderWarnings'),panel('CODE DISTRIBUTION',kv('codeCounts')),panel('DUPLICATES',kv('duplicates','No duplicates.')),panel('DRAW PROBABILITY / {drawChip}',kv('drawOdds'),text('At least one copy in a uniformly random draw from 30 chips. Regular/Tag forcing and in-battle draws are excluded from this model.','muted')))
 library=page('library',title('CHIP LIBRARY','USA-accessible chips, including tradable opposite-version chips.'),box(choose('ALL','libMode','all'),choose('MISSING','libMode','missing'),choose('OWNED','libMode','owned'),choose('P.A.','libMode','pa'),typ='row',cl='toolbar'),
  box(action('CLASS','cycle',['libKind']),action('CODE','cycle',['libCode']),action('A–Z GROUP','cycle',['libLetter']),action('RESET','resetLibrary'),typ='row',cl='toolbar'),text('{libraryFilter}','micro'),pager('libPage','libraryPage'),listing('library',chiprow(),'No chips match these filters.'),scroll=False)
 chip=page('chip',dict(type='button',text='‹ BACK',onClick='back',**{'class':'small-button'}),box(dict(type='image',src='$detail.art',**{'class':'chip-art'}),box(text('{detail.kind}','eyebrow'),text('{detail.name}','detail-title'),text('{detail.code} / {detail.mb} MB / {detail.element}','note'),text('{detail.libraryStatus}','micro'),text('{detail.artCaption}','micro'),cl='grow'),typ='row',cl='panel'),
  panel('CHIP DATA',text('POWER {detail.powerText} / LIBRARY NO. {detail.number}','summary'),text('{detail.description}','objective'),text('{detail.descStatus}','micro')),panel('CODES / PACK STOCK',text('{detail.codes}','code-string'),kv('detail.stock'),text('Pack {detail.totalStock} / In folders {detail.inFolders}','note')),
  panel('SHOP OFFERS FOR THIS CHIP',kv('shopOffers','No direct shop offers found.')),box(dict(type='button',text='SHOP SCOUT',onClick=[{'set':{'shopMode':'selected','shopPage':0}},{'navigate':'shops'}],**{'class':'button'}),nav('DRAW ODDS','analysis'),nav('DAMAGE LAB','tools'),typ='row',cl='toolbar'))
 inventory=page('inventory',title('INVENTORY','{subCapacity} SubChips Per Type'),panel('SUBCHIPS',kv('subchips')),panel('KEY ITEMS',kv('keyItems','No key items.')),panel('UPGRADE ITEMS',kv('upgradeItems')))
 progress=page('progress',title('COLLECTION TRACKER'),panel('REGISTERED USA CHIP IDS',kv('collection'),text('Mega totals include both version rosters. Traded counterparts may share an in-game library number.','micro')),panel('PERMANENT UPGRADES',kv('progressRows')),panel('REQUEST PROGRESS',text('{collectionRequests}','summary')),nav('FIND MISSING CHIPS','library'))
 navicust=page('navicust',title('NAVI CUSTOMIZER','{ncpSummary}'),listing('ncpGrid',text('{label}','ncp-cell',classIf={'outside':'$outer'},bindStyle={'background-color':'{color}','color':'{ink}'}),cl='ncp-grid'),text('Outer squares show the off-grid margin. The center row marks the command line. Numbers match placement slots.','micro'),
  listing('ncpParts',box(text('{label}','row-label'),text('{value}','note'),text('{note}','muted'),cl='data-row',onClick={'set':{'ncp':'{id}'}}),'No installed programs.'),panel('{ncpDetail.name}',text('{ncpDetail.description}','objective'),text('{ncpDetail.status}','micro')),nav('ACTIVE ABILITIES / BUGS','navi'))
 navi=page('navi',title('{navi} / STATUS'),panel('LIVE STATS',kv('naviStats')),panel('ABILITY FLAGS',kv('abilities')),panel('BUG INDICATORS',kv('bugs','No listed bug indicators are active.')),panel('{beastUnlock}',listing('crosses',box(dict(type='image',src='$icon',**{'class':'cross-icon'}),text('{label}','cross-name'),text('{value}','cross-state'),cl='cross-card',classIf={'locked':'$locked'}),cl='cross-grid')),text('Unlocks use persistent Cross flags. Battle availability can also depend on current form, weakness hits and battle rules.','micro'))
 battle=page('battle',title('BATTLE TELEMETRY','{battleState}'),panel('{navi}',text('{battleHp} / {battleMaxHp} HP','hp-small'),dict(type='bar',value='$battleHp',maxKey='$battleMaxHp',**{'class':'hp-bar'})),
  box(listing('panels',box(dict(type='image',src='$texture',**{'class':'panel-texture'}),dict(type='image',src='$icon',visibleIf='$player',**{'class':'field-avatar'}),text('{label}','field-target',visibleIf='$occupied'),cl='battle-cell'),cl='battle-grid'),text('Position Map / Terrain Not Shown','field-caption'),cl='field-frame'),panel('CUSTOM GAUGE',dict(type='bar',value='$customGauge',max=16384,**{'class':'hp-bar'}),kv('battleAbilities','Battle details appear during combat.')),
  panel('ENEMIES',listing('enemies',box(box(text('{marker}  {label}','row-label'),text('{value}','row-value'),typ='row',cl='key-row'),dict(type='bar',value='$hp',maxKey='$maxHp',**{'class':'hp-bar'}),text('{note}','micro'),cl='data-row'),'No active enemies.')),
  text('Actor names are decoded from the ROM. The panel diagram marks positions; it does not classify terrain, traps or panel ownership changes.','micro'))
 atlas=page('atlas',title('AREA ATLAS','{atlasLabel}'),box(action('‹ GROUP','bump',['atlasGroup',-1]),action('CURRENT AREA','currentAtlas'),action('GROUP ›','bump',['atlasGroup',1]),typ='row',cl='toolbar'),kv('atlasRooms','No named rooms in this group.'),panel('CURRENT AREA WARP DESTINATIONS',kv('warps','No safe warp table available in this state.')),text('{arrival}','micro'),text('This is a room and destination directory. It does not claim that a listed path is currently unlocked.','micro'))
 session=page('session',title('SESSION JOURNAL','Live game-time changes since this pack connected.'),kv('sessionRows'),panel('RECENT EVENTS',kv('sessionLog')),text('Session history resets on pack reload or loading an earlier game time. It is not written to the ROM or save.','micro'))
 flags=page('flags',title('FLAG LAB','{flagLabel}'),pager('flagPage','flagLabel'),box(*[choose(label,'flagPage',num//32) for label,num in [('STORY',0x400),('CROSSES',0xe0),('JOBS',0x1b60),('CHIPS',0x1e20)]],typ='row',cl='toolbar'),kv('flags'),panel('CURRENT POINTERS',kv('pointerRows')),text('Flags without a verified meaning remain numeric. Pointer values can move during battle; all reads follow the toolkit.','micro'))
 tools=page('tools',title('DAMAGE CALCULATOR','Select a chip in the folder or library first.'),panel('{calcChip}',text('{calcDamage}','hp-small'),text('{calcFormula}','note')),box(action('BOOST −10','bump',['boost',-10]),text('+{calcBoost}','summary'),action('BOOST +10','bump',['boost',10]),typ='row',cl='toolbar'),
  box(action('HITS −','bump',['hits',-1]),text('{calcHits} HITS','summary'),action('HITS +','bump',['hits',1]),typ='row',cl='toolbar'),box(action('SYNCHRO {calcSynchro}','toggle',['synchro']),action('WEAKNESS {calcWeakness}','toggle',['weakness']),typ='row',cl='toolbar'),text('Simple arithmetic model for chips whose per-hit damage follows this formula. Special scaling, armor, terrain, multi-hit behavior and chip-specific boost rules can differ.','note'),panel('SELECTED CHIP DRAW ODDS',text('{drawChip}','summary'),kv('drawOdds'),text('Uniform random draw model / Regular and Tag forcing excluded.','micro')))
 guide=page('guide',title('FIELD GUIDE'),panel('CHIP CHAINS',text('Select matching letters or matching chip names together. * is a wildcard. Regular chips affect the opening Custom screen; Tag chips can arrive together.','note')),panel('ELEMENTS',text('Fire → Wood → Elec → Aqua → Fire. The arrow points to the elemental weakness. Sword / Wind / Cursor / Break interactions depend on the target’s form or property.','note')),panel('FULL SYNCHRO',text('Counters can grant Full Synchro. Read the emotion window in the game before committing a boosted chip. The calculator is a planning aid.','note')),panel('NAVICUST',text('Solid programs generally need the command line. Plus parts generally should avoid it. Same-color contact, too many colors and off-grid placement can introduce bugs. BugStop and other rules can affect the outcome; active indicators appear in NAVI.','note')),panel('USA CONTENT',text('These packs match the original USA ROMs. Japanese-only maps, Patch Cards and cut chips are not silently treated as available. P.A. reference includes ROM entries that may be unavailable; the game remains authoritative.','note')))
 about=page('about',title('PET SETTINGS / 0.11.1'),panel('LCD SCREEN',action('LCD SCREEN: {lcdLabel}','cycleLCD'),text('Classic matches the built-in LCD Grid seam brightness. Soft lightens the grid; Clean removes it. This companion-only display setting does not change the game shader.','note')),action('AUTO BATTLE PAGE: {autoBattleLabel}','toggle',['autoBattle']),action('UNPOSTED REQUESTS: {spoilerLabel}','toggle',['showLocked']),
  panel('THIS BUILD',text('Optional tap-only game controls. No background writes, gameScript or direct save-file writes.','note')),panel('VERIFICATION',text('Initial-game snapshots from both ROMs plus synthetic edge cases are checked locally. Late-game content and actual GBADuo performance still need hardware testing. Unresolved script branches are labeled partial.','note')),panel('ROM IDENTITY',text('{romIdentity}','mono')),text('References: GBADuo pack docs, dism-exe/bn6f, Prof9/TextPet and tangobattle/tango. Text and artwork are read from your ROM at runtime.','micro'))
 pa=page('pa',title('PROGRAM ADVANCE WORKSHOP','{paSummary}'),box(*[choose('FOLDER '+str(i+1),'folder',i) for i in range(3)],typ='row',cl='toolbar'),
  text('Recipes come from this ROM’s combination table. FOLDER READY checks ingredients and code compatibility; select chips in the displayed order in the game.','micro'),
  listing('paRecipes',box(box(text('{label}','row-label'),text('{value}','row-value'),typ='row',cl='key-row'),text('{note}','note'),text('{state}','micro'),cl='data-row',onClick=[{'set':{'chip':'{id}'}},{'navigate':'chip'}]),'No compatible recipes.'))
 shops=page('shops',title('SHOP SCOUT','{shopSummary}'),box(*[choose(label,'shopMode',mode) for label,mode in [('MISSING CHIPS','missing'),('SELECTED CHIP','selected'),('UPGRADES','upgrades'),('ALL','all')]],typ='row',cl='toolbar'),text('{shopModeLabel}','eyebrow'),pager('shopPage','shopPageLabel'),
  listing('shopRows',box(box(text('{label}','row-label'),text('{value}','row-value'),typ='row',cl='key-row'),text('{note}','note'),text('{state}','micro'),cl='data-row'),'No matching direct-shop offers.'),
  text('Locations are ROM NPC-script references across story chapters; access and vendor presence are not verified. Current-area references sort first. BUDGET FITS checks currency, stock and the LinkNavi HP-memory restriction; capacity limits may still apply. Chip Order is excluded.','micro'))
 # Application launcher: illustrated commands, grouped by their purpose.
 all_apps=[('mission','MISSION','Next objective'),('requests','REQUESTS','Job board'),('atlas','ATLAS','Area directory'),('folder','FOLDER','Battle chips'),('library','LIBRARY','Chip collection'),('pa','P.A. LAB','Combinations'),('navicust','NAVICUST','Installed parts'),('navi','NAVI','Crosses & abilities'),('battle','BATTLE','Live telemetry'),('analysis','FOLDER LAB','Codes & draw odds'),('shops','SHOP SCOUT','Offers & budgets'),('inventory','INVENTORY','Items & supplies'),('progress','COLLECTION','Progress tracker'),('session','JOURNAL','Session events'),('tools','CALCULATOR','Damage planning'),('flags','FLAG LAB','Event inspector'),('guide','FIELD GUIDE','Game reference'),('about','SETTINGS','PET preferences'),('map','LIVE MAP','Area scanner'),('optimizer','DECK BUILDER','Owned chip presets')]
 hub=page('home',title('APPLICATIONS','Select a PET function'),box(*[box(icon('$appArt.'+b,'app-icon'),box(text(a,'app-name'),text(subtitle(c),'app-caption'),cl='app-copy'),text(str(i+1).zfill(2),'app-index'),typ='row',cl='app-tile',onClick={'navigate':b}) for i,(b,a,c) in enumerate(all_apps)],cl='app-grid'))
 # Give the existing screens their own semantic regions rather than a uniform card stack.
 mission['child']['children'][1]['class']='panel briefing'
 chip['child']['children'][1]['class']='panel chip-showcase'
 battle['child']['children'][1]['class']='panel combat-health'
 bc=battle['child']['children']
 gauge=bc[3];abilities=gauge['children'].pop()
 battle['child']['children']=[bc[0],bc[1],box(bc[2],bc[4],typ='row',cl='tactical'),gauge,panel('BATTLE STATUS',abilities),bc[5]]
 nc=navicust['child']['children']
 navicust['child']['children']=[nc[0],box(nc[1],nc[3],typ='row',cl='cust-workspace'),nc[4],nc[5],nc[2]]

 # The same Now page presents a purpose-built view for each verified context.
 now_hero=box(box(dict(type='image',src='$naviPortrait',**{'class':'now-portrait'}),cl='now-portrait-well'),
  box(box(text('{navi}.EXE','now-navi'),text('{nowHpLabel}','now-hp-label'),typ='row',cl='now-name-row'),
   box(text('{nowHp}','now-hp'),text('/ {nowMaxHp}','now-hp-max'),text('{nowHpPercent}','now-percent'),typ='row',cl='now-health-row'),
   dict(type='bar',value='$nowHp',maxKey='$nowMaxHp',**{'class':'hp-bar'}),cl='now-health'),box(text('CURRENT FORM','hero-form-kicker'),dict(type='image',src='$activeFormArt',**{'class':'hero-form-art'}),text('{currentFormLabel}','hero-form-label'),cl='hero-form-status'),cl='now-hero',typ='row',visibleIf='$showNowHero',classIf={'danger':'$nowAlert','compact':'$nowCompact'})
 now_brief=box(box(dict(type='image',src='$megaPortrait',**{'class':'brief-portrait'}),box(text('{nowTitle}','now-title'),text('{nowSubtitle}','now-subtitle'),cl='grow'),typ='row',cl='brief-heading'),
  text('{nowBody}','now-objective'),cl='now-brief',visibleIf='$nowBrief',classIf={'danger':'$nowAlert','report-ready':'$nowRequest'})
 now_combat=box(box(text('{nowForm}','form-name'),text('{nowBeast}','beast-counter'),typ='row',cl='form-strip'),
  box(deepcopy(bc[2]),deepcopy(bc[4]),typ='row',cl='tactical'),box(text('{nowGaugeLabel}','now-subtitle'),dict(type='bar',value='$customGauge',max=16384,**{'class':'hp-bar'}),cl='now-gauge'),visibleIf='$nowBattle',cl='now-combat')
 now_shop=box(box(text('{nowTitle}','now-title'),text('{nowSubtitle}','now-subtitle'),typ='row',cl='now-shop-heading'),text('{nowBody}','wallet-line'),
  listing('nowShopRows',box(icon('$icon','offer-icon'),box(text('{label}','offer-name'),text('{tag} / {budget}','offer-note'),cl='grow'),text('{value}','offer-price'),typ='row',cl='offer-row',onClick=[{'set':{'chip':'{id}','chipCode':'{code}'}},{'navigate':'{page}'}]),'Open Shop Scout for this vendor.'),visibleIf='$nowShop',cl='now-shop')
 now_recap=box(box(text('{nowTitle}','now-title'),action('CONTINUE','dismissRecap'),typ='row',cl='now-shop-heading'),text('{nowSubtitle}','now-subtitle'),
  listing('nowRecapRows',box(text('{label}','eyebrow'),text('{value}','recap-value'),text('{note}','micro'),cl='recap-stat'),cl='recap-grid'),text('{nowBody}','micro'),visibleIf='$nowRecap',cl='now-recap')
 now_shop['children'][2]['visibleIf']='$nowDirectShop'
 now_shop['children'].append(text('Review missing chips in your Library before choosing an order in the game.','now-objective',visibleIf='$nowChipOrder'))
 context_commands=listing('contextActions',box(icon('$icon','context-icon'),box(text('{label}','context-command-name'),text('{caption}','context-command-caption'),cl='grow'),typ='row',cl='context-command',classIf={'primary':'$primary'},onClick=[{'set':{'request':'{request}','shopMode':'{shopMode}','currentShop':'{currentShop}','shopPage':0}},{'navigate':'{page}'}]),cl='context-commands')
 context_commands['visibleIf']='$nowContextActions'
 status=page('status',box(box(dict(type='image',src='$operatorPortrait',**{'class':'operator-mini'}),text('OPERATOR / NOW','eyebrow'),typ='row',cl='operator-identity'),text('{contextLabel}','context-label'),typ='row',cl='now-kicker'),box(now_hero,now_brief,now_combat,now_shop,now_recap,context_commands,box(text('{folderSummary}','now-folder-summary'),text('{zenny} Z / {bugfrags} BF','now-wallet'),typ='row',cl='now-footer',visibleIf='$nowBrief'),cl='now-body'),
  box(text('{gameMenuMessage}','micro'),listing('nowQuickActions',box(icon('$icon','now-quick-icon'),text('{label}','now-quick-label'),typ='row',cl='now-quick-button',onClick={'call':'openGameMenu','args':['{menu}']}),cl='now-quick-strip'),cl='now-game-menu'),scroll=False)
 nv=navi['child']['children']
 beast_identity=box(dict(type='image',src='$versionBeastArt',**{'class':'beast-showcase-art'}),box(text(version.upper()+' BEAST','beast-showcase-name'),text('{beastUnlock}','beast-unlock'),text('Cross System / Beast Out','beast-showcase-subtitle'),cl='grow'),typ='row',cl='beast-showcase')
 nv[4]['children'][0]['text']='{fusionHeading}'
 navi['child']['children']=[nv[0],beast_identity,box(choose('CROSS FORMS','fusionMode','cross'),choose('BEAST FUSIONS','fusionMode','beast'),typ='row',cl='toolbar'),nv[4],nv[1],nv[2],nv[3],nv[5]]
 pages=[status,hub,mission,requests,request,folder,analysis,library,chip,inventory,progress,navicust,navi,battle,atlas,session,flags,tools,guide,about,pa,shops]
 from layout_experience import enhance
 pages=enhance(pages)
 waiting=box(
  box(text('NET LINK / STANDBY','link-kicker'),text('PET CONNECTION','link-kicker'),typ='row',cl='link-topline'),
  box(
   box(box(text('NAVI SIGNAL','link-micro'),text('01','link-port'),typ='row',cl='link-art-top'),
    box(dict(type='image',src='$linkMegaArt',visibleIf='$linkVerified',**{'class':'link-mega'}),text('?',visibleIf='$linkMismatch',**{'class':'link-unknown'}),cl='link-chamber'),
    box(dict(type='image',src='$megaPortrait',**{'class':'link-mini'}),text('MEGAMAN.EXE','link-callsign'),typ='row',cl='link-art-label'),cl='link-art'),
   box(text('{linkTitle}','link-title'),text('{linkSubtitle}','link-subtitle'),
    listing('linkBars',box(cl='link-segment',classIf={'lit':'$lit'}),cl='link-signal'),
    text('{linkSignal}','link-signal-label'),text('{linkInstruction}','link-instruction'),cl='link-copy'),typ='row',cl='link-hero'),
  box(box(text('01','link-step'),box(text('Game Identity','link-check-name'),text('{linkIdentity}','link-check-detail'),cl='grow'),text('{linkRom}','link-result'),typ='row',cl='link-check'),
   box(text('02','link-step'),box(text('Navi Session','link-check-name'),text('Start Or Continue To Connect','link-check-detail'),cl='grow'),text('Standing By','link-pending'),typ='row',cl='link-check'),cl='link-checks'),
  box(dict(type='image',src='$versionBeastArt',**{'class':'link-beast'}),box(text(version.upper()+' LINK SYSTEM','link-footer-name'),text('{linkNote}','link-footer-note'),cl='grow'),typ='row',cl='link-footer'),
  cl='waiting link-screen',visibleIf='$waiting',classIf={'mismatch':'$linkMismatch'})
 return box(box(box(dict(type='image',src='$megaPortrait',**{'class':'header-emblem'}),box(text('PET / LINK SYSTEM','eyebrow'),text('MEGAMAN.EXE','brand')),typ='row',cl='header-identity'),box(icon('asset:edition-emblem.png','edition-icon'),text(version.upper(),'edition'),typ='row',cl='version-identity'),typ='row',cl='header'),box(text('{location}','location'),text('{connection}','connection'),typ='row',cl='location-row'),
  waiting,
  dict(type='pages',initial='status',pages=pages,visibleIf='$ready',**{'class':'content'}),
  box(*[box(icon('$'+{'navi':'gameNavi','mission':'gameMail','navicust':'gameBook'}[symbol],'nav-icon'),text(label,'nav-label'),text(number,'nav-number'),typ='row',cl='nav',classIf={'selected':'$nav'+key},onClick={'navigate':dest}) for label,dest,symbol,number,key in [('NOW','status','navi','01','Status'),('MISSION','mission','mission','02','Mission'),('APPS','home','navicust','03','Apps')]],typ='row',cl='navbar',visibleIf='$ready'),text('{_scriptError}','error',visibleIf='$_scriptError'),box(cl='lcd-overlay lcd-classic',visibleIf='$lcdClassic'),box(cl='lcd-overlay lcd-soft',visibleIf='$lcdSoft'),cl='screen edition-'+version.lower())
