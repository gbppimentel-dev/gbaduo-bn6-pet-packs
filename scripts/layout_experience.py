"""Task-oriented inner screens, informed by BN1's persistent chip card/list design."""
def enhance(pages):
 from layout_full import box,text,icon,title,page,nav,action,choose,panel,kv,listing,pager
 by={p['name']:p for p in pages}
 def head(name,sub):
  return box(icon('$pageIcon','workspace-icon'),box(text(name,'workspace-title'),text(sub,'workspace-caption'),cl='grow'),nav('‹ APPS','home'),typ='row',cl='workspace-head')
 def tab(label,key,value):
  node=choose(label,key,value);node['class']='workspace-tab';node['classIf']={'is-selected':'$selected_'+key+'_'+str(value)};return node
 def tabs(key,options):return box(*[tab(label,key,val) for label,val in options],typ='row',cl='workspace-tabs')
 def shell(name,label,sub,*children,scroll=True):return page(name,head(label,sub),*children,scroll=scroll)
 def message(src,label,body,small=''):
  return box(dict(type='image',src=src,**{'class':'dialog-portrait'}),box(text(label,'dialog-speaker'),text(body,'dialog-copy'),*([text(small,'dialog-footnote')] if small else []),cl='grow'),typ='row',cl='navi-dialog')
 def card():
  return box(text('{detail.kind}','eyebrow'),text('{detail.name}','selected-chip-name'),text('{detail.mb} MB / {detail.element}','micro'),box(dict(type='image',src='$detail.art',**{'class':'selected-chip-art'}),cl='selected-art-frame'),box(text('{detail.code}','selected-code'),text('{detail.powerText}','selected-power'),text('DMG','micro'),typ='row',cl='selected-chip-strip'),text('{detail.description}','selected-description'),text('Codes {detail.codes}','code-string'),text('Pack {detail.totalStock} / Folders {detail.inFolders}','micro'),nav('FULL CHIP CARD ›','chip'),cl='selected-chip-card')
 def rows(key,folder=False):
  return listing(key,box(text('›','chip-cursor'),text('{slotLabel}' if folder else '{number}','slot'),dict(type='image',src='$icon',**{'class':'chip-icon'}),box(text('{name}','chip-name'),text('{marker}' if folder else '{note}','micro'),cl='grow'),text('{code}' if folder else '{value}','row-chip-code'),typ='row',cl='workspace-chip-row',classIf={'is-selected':'$selected'},onClick={'set':{'chip':'{id}','chipCode':'{code}','folderSlot':'{slot}'}}),'No chips match this view.',cl='workspace-chip-list')
 by['mission']=shell('mission','MISSION CONTROL','A Briefing From Your Navi',tabs('missionTab',[('BRIEFING','briefing'),('REQUESTS','requests'),('SIGNALS','signals')]),
  box(box(text('CURRENT LOCATION','eyebrow'),text('{missionLocation}','mission-area'),text('{activeJobCount} Active Requests','mission-counter'),cl='mission-locator'),message('$megaPortrait','MEGAMAN.EXE / NEXT OBJECTIVE','{objective}','{hintConfidence}'),
   box(nav('REQUEST BOARD ›','requests'),nav('AREA DIRECTORY ›','atlas'),typ='row',cl='workspace-actions'),cl='mission-briefing',visibleIf='$missionOverview'),
  box(message('$operatorPortrait','REQUEST DESK','Your accepted jobs appear here. When a goal is met, return to the client to finish the request.'),listing('activeRequests',box(icon('$mailIcon','workspace-icon'),box(text('{name}','row-label'),text('{note}','micro'),cl='grow'),text('{value}','status-pill'),typ='row',cl='request-ticket',onClick=[{'set':{'request':'{id}'}},{'navigate':'request'}]),'No accepted requests. Check the board when it becomes available.'),nav('OPEN REQUEST BOARD ›','requests'),visibleIf='$missionRequests',cl='workspace-stack'),
  box(text('HOW THIS ADVICE WAS CHOSEN','eyebrow'),text('The game’s story state and event flags select Navi advice. These signals explain the briefing; they are not steps to complete.','note'),panel('STORY SIGNAL',text('{chapterCode}','mono')),kv('hintTrace','This advice needs no flag branch.'),visibleIf='$missionSignals',cl='workspace-stack'))
 by['requests']=shell('requests','REQUEST BBS','{requestSummary}',message('$operatorPortrait','REQUEST DESK','Choose a posted job to read its client brief. Accepted jobs stay at the top; Report Back means the objective is met.'),
  box(action('HIDDEN POSTS: {spoilerLabel}','toggle',['showLocked']),text('{requestVisibility}','micro'),typ='row',cl='workspace-actions'),
  listing('requests',box(icon('$mailIcon','workspace-icon'),box(text('{name}','ticket-title'),text('{note}','micro'),cl='grow'),text('{value}','status-pill'),text('›','ticket-arrow'),typ='row',cl='request-ticket',classIf={'ticket-complete':'$complete','ticket-report':'$report'},onClick=[{'set':{'request':'{id}'}},{'navigate':'request'}]),'The Request BBS unlocks as the story advances.'))
 by['request']=shell('request','REQUEST BRIEF','{requestDetail.name}',nav('‹ REQUEST BOARD','requests'),
  box(text('{requestDetail.value}','status-pill'),text('{requestDetail.name}','request-name'),cl='request-masthead'),
  box(*[box(text(number,'step-number'),text(label,'step-label'),cl='quest-step',classIf={'step-done':flag}) for number,label,flag in [('01','Accept','$requestAccepted'),('02','Meet The Goal','$requestGoal'),('03','Report Back','$requestComplete')]],typ='row',cl='quest-progress'),
  message('$operatorPortrait','CLIENT BRIEF','{requestDetail.description}','{requestDetail.textStatus}'),text('Follow the original client brief. The tracker reports game flags; it does not complete objectives for you.','micro'))
 by['folder']=shell('folder','CHIP FOLDER','{folderViewLabel}',tabs('folder',[('FOLDER 1',0),('FOLDER 2',1),('EXTRA',2)]),
  box(card(),box(box(text('NO. / CHIP','eyebrow'),text('CODE','eyebrow'),typ='row',cl='list-column-head'),rows('folder',True),cl='chip-list-frame'),typ='row',cl='chip-workbench'),
  box(nav('FOLDER LAB','analysis'),nav('P.A. LAB','pa'),action('{regularLabel}','setRegular',['{selectedFolder}','{selectedSlot}','{regularChipId}','{regularChipCode}']),action('CLEAR REG','clearRegular',['{selectedFolder}']),typ='row',cl='workspace-actions'),text('{controlMessage}','control-feedback',visibleIf='$ui.controlMessage'),scroll=False)
 library_tabs=tabs('libMode',[('ALL','all'),('MISSING','missing'),('OWNED','owned'),('P.A.','pa')]);library_tabs['children'].append(action('FILTERS','toggle',['showFilters']))
 by['library']=shell('library','CHIP LIBRARY','Select A Chip / Keep Its Card In View',library_tabs,
  box(action('CLASS','cycle',['libKind']),action('CODE','cycle',['libCode']),action('A–Z','cycle',['libLetter']),action('RESET','resetLibrary'),typ='row',cl='workspace-actions',visibleIf='$showFilters'),
  box(card(),box(text('{libraryFilter}','list-column-head'),rows('library'),pager('libPage','libraryPage'),cl='chip-list-frame'),typ='row',cl='chip-workbench'),scroll=False)
 by['inventory']=shell('inventory','ITEMS & SUBCHIPS','{subCapacity} SubChips Per Type',tabs('inventoryTab',[('SUBCHIPS','subchips'),('KEY ITEMS','keys'),('UPGRADES','upgrades')]),
  box(listing('subchips',box(icon('$itemIcon','workspace-icon'),box(text('{label}','supply-name'),text('{description}','micro'),cl='grow'),text('× {qty}','supply-count'),typ='row',cl='supply-card',classIf={'has-stock':'$hasStock'}),cl='supply-grid'),text('Items are shown from your inventory. Practice Heal is a separate assist in Navi → Practice; it does not consume an item.','micro'),visibleIf='$inventorySubs',cl='workspace-stack'),
  box(kv('keyItems','No key items found.'),visibleIf='$inventoryKeys',cl='item-ledger'),box(kv('upgradeItems','No upgrades recorded.'),visibleIf='$inventoryUpgrades',cl='item-ledger'))
 by['pa']=shell('pa','PROGRAM ADVANCES','{paSummary}',tabs('folder',[('FOLDER 1',0),('FOLDER 2',1),('EXTRA',2)]),
  box(icon('$libraryIcon','workspace-icon'),box(text('BUILD A CHIP CHAIN','row-label'),text('Read left to right: ingredients → matching codes → folder readiness.','micro'),cl='grow'),typ='row',cl='recipe-guide'),
  listing('paRecipes',box(box(dict(type='image',src='$icon',**{'class':'recipe-art'}),text('{state}','recipe-record'),cl='recipe-art-well'),box(box(text('{label}','recipe-name'),text('{value}','status-pill'),typ='row',cl='key-row'),text('{note}','recipe-ingredients'),text('VIEW P.A. CHIP ›','recipe-link'),cl='grow'),typ='row',cl='recipe-card',classIf={'recipe-ready':'$ready'},onClick=[{'set':{'chip':'{id}'}},{'navigate':'chip'}]),'No recipes available for this view.'))
 by['analysis']=shell('analysis','FOLDER LAB','Composition / Codes / Draw Odds',tabs('folder',[('FOLDER 1',0),('FOLDER 2',1),('EXTRA',2)]),
  box(*[box(text(label,'metric-label'),text(value,'metric-number'),cl='composition-meter') for label,value in [('STANDARD','{analysis.standard}'),('MEGA','{analysis.mega} / {analysis.megaLimit}'),('GIGA','{analysis.giga} / {analysis.gigaLimit}')]],typ='row',cl='composition-dashboard'),
  text('{analysis.codes} Letter Codes / {analysis.stars} Wildcards / {analysis.total} Chips','summary'),
  box(text('CODE DISTRIBUTION','eyebrow'),listing('codeCounts',box(text('{label}','code-gauge-letter'),box(dict(type='bar',value='$count',max=30,**{'class':'hp-bar'}),cl='grow'),text('{value}','code-gauge-count'),typ='row',cl='code-gauge-row')),cl='workspace-stack'),
  panel('FOLDER CHECK',kv('folderWarnings')),panel('DUPLICATE CHIPS',kv('duplicates','No duplicates.')),panel('DRAW ODDS / {drawChip}',kv('drawOdds'),text('Uniform random draws. Regular and Tag forcing are excluded.','micro')),nav('RETURN TO FOLDER','folder'))
 by['atlas']=shell('atlas','AREA ATLAS','{atlasLabel}',box(action('‹ GROUP','bump',['atlasGroup',-1]),action('CURRENT AREA','currentAtlas'),action('GROUP ›','bump',['atlasGroup',1]),typ='row',cl='workspace-actions'),
  listing('atlasRooms',box(icon('$pageIcon','workspace-icon'),box(text('{label}','ticket-title'),text('{note}','micro'),cl='grow'),text('{value}','map-room-code'),typ='row',cl='atlas-room',classIf={'is-current':'$current'}),'No named rooms in this group.'),
  panel('DESTINATIONS FROM HERE',listing('warps',box(text('›','ticket-arrow'),box(text('{label}','row-label'),text('{note}','micro'),cl='grow'),typ='row',cl='warp-route'),'No destination table available.')),
  text('A room directory, not a live route planner. Story gates can block listed destinations.','micro'))
 by['shops']=shell('shops','SHOP SCOUT','Compare Stock / Prices / Your Budget',
  box(text('{zenny} Z','wallet-amount'),text('{bugfrags} BF','wallet-amount'),text('YOUR WALLET','eyebrow'),typ='row',cl='shop-wallet'),
  tabs('shopMode',[('MISSING','missing'),('THIS CHIP','selected'),('UPGRADES','upgrades'),('ALL','all')]),
  text('{shopSummary}','note'),pager('shopPage','shopPageLabel'),
  listing('shopRows',box(icon('$icon','workspace-icon'),box(box(text('{label}','ticket-title'),text('{value}','offer-price'),typ='row',cl='key-row'),text('{state}','shop-offer-state'),text('{note}','micro'),cl='grow'),typ='row',cl='shop-offer',classIf={'budget-fit':'$affordable','shop-here':'$here'}),'No matching offers.'),
  text('Shop locations are references across chapters. Stock and budget do not guarantee current access. Purchasing stays in the game.','micro'))
 # A real area background with live pins. Zoom affects this companion map only.
 terrain=dict(type='image',src='$mapImage',bindStyle={'left':'{mapImageLeft}%','top':'{mapImageTop}%','width':'{mapImageWidth}%','height':'{mapImageHeight}%'},**{'class':'map-terrain'})
 pins=listing('mapPins',box(dict(type='image',src='$icon',**{'class':'map-pin-art'}),cl='map-pin',bindStyle={'left':'{x}%','top':'{y}%'},classIf={'is-selected':'$selected','is-ghost':'$ghost','is-player':'$player'},onClick={'set':{'mapSelected':'{id}'}}),cl='map-pin-layer')
 viewport=box(box(terrain,pins,cl='map-canvas'),typ='box',cl='map-viewport',zoom={'min':1,'max':4,'state':'mapZoom'},visibleIf='$mapAvailable')
 by['map']=shell('map','LIVE AREA MAP','{mapArea}',
  box(action('−','mapZoom',[-1]),text('{mapZoomLabel}','map-zoom-label'),action('+','mapZoom',[1]),action('SCAN AREA','mapZoom',[0]),nav('AREA DIRECTORY','atlas'),typ='row',cl='workspace-actions'),viewport,
  text('{mapMessage}','micro'),text('{mapCounts}','note'),
  box(action('{mapNPCLabel}','toggle',['mapShowNPCs']),action('{mapItemLabel}','toggle',['mapShowItems']),action('{mapObjectLabel}','toggle',['mapShowObjects']),typ='row',cl='workspace-actions'),
  box(text('{mapSelected.label}','ticket-title'),text('{mapSelected.note}','note'),text('{mapSelected.value}','micro'),cl='map-selection'),
  box(*[box(dict(type='image',src=('asset:map-pin-'+kind+'.png') if kind!='player' else '$megaPortrait',**{'class':'map-legend-icon'}),text(label,'micro'),typ='row',cl='map-legend-item') for kind,label in [('player','You'),('npc','NPC'),('item','Data'),('locked','Locked'),('gate','Gate'),('site','Inactive')]],typ='row',cl='map-legend'),
  text('Pin positions are live. Terrain is the base map. Unknown gate locks are labeled unverified; inactive item sites may be collected or not spawned.','micro'),
  listing('mapPoints',box(dict(type='image',src='$icon',**{'class':'poi-symbol'}),box(text('{label}','row-label'),text('{note}','micro'),cl='grow'),text('›','ticket-arrow'),typ='row',cl='poi-row',onClick={'set':{'mapSelected':'{id}'}}),'No active points found.'))
 by['optimizer']=shell('optimizer','DECK BUILDER','Your Chips / Your Game Folder',
  box(action('BALANCED','buildDeck',['balanced','{optimizerTarget}']),action('POWER','buildDeck',['power','{optimizerTarget}']),action('SURVIVAL','buildDeck',['survival','{optimizerTarget}']),typ='row',cl='workspace-actions'),
  box(action('FOLDER 1','buildDeck',['{optimizerStyle}',0]),action('FOLDER 2','buildDeck',['{optimizerStyle}',1]),text('{optimizerTargetLabel}','status-pill'),typ='row',cl='workspace-actions'),
  box(box(text('{optimizerSummary}','builder-summary'),text('{optimizerCounts}','note'),text('{optimizerMessage}','builder-message'),action('RESCAN & BUILD','buildDeck',['{optimizerStyle}','{optimizerTarget}']),cl='builder-plan'),
   box(text('PROPOSED / 30 CHIPS','eyebrow'),listing('optimizerRows',box(text('{slot}','slot'),dict(type='image',src='$icon',**{'class':'chip-icon'}),box(text('{name}','chip-name'),text('{kind}','micro'),cl='grow'),text('{code}','chip-code'),typ='row',cl='builder-chip-row'),'No Pending Proposal / Rescan To Build'),cl='builder-preview'),typ='row',cl='builder-workbench'),
  box(action('SAVE PRESET','saveDeck',[False]),action('SAVE & EQUIP','saveDeck',[True]),action('UNDO LAST APPLY','undoDeck'),typ='row',cl='workspace-actions'),
  text('Saving exchanges owned chips with your Pack. Use SAVE in the game to keep the folder after closing.','micro'),
  text('A code-focused heuristic, not a guaranteed best deck for every enemy. Regular/Tag choices are preserved when their chips remain.','micro'),
  scroll=False)
 by['atlas']['child']['children'].insert(1,nav('LIVE MAP / CURRENT AREA ›','map'))
 # Forms, diagnostics and experimental controls are distinct tasks, not one long dump.
 old=by['navi']['child']['children'];forms=old[1:4];rest=old[4:]
 practice=box(message('$megaPortrait','PRACTICE ASSISTS','Practice Heal restores HP without spending items. Buster controls change your current levels; NaviCust may recalculate them.'),
  box(action('PRACTICE HEAL','practiceHeal'),action('RESTORE BUSTER','restoreBuster'),typ='row',cl='workspace-actions'),
  *[box(text(label,'buster-label'),action('−','adjustBuster',[i,-1]),text('{'+key+'}','buster-value'),action('+','adjustBuster',[i,1]),typ='row',cl='buster-control') for i,label,key in [(1,'ATTACK','attack'),(2,'RAPID','rapid'),(3,'CHARGE','charge')]],
  text('{controlMessage}','control-feedback'),nav('GAME CONTROL SETTINGS ›','about'),visibleIf='$naviPractice',cl='workspace-stack practice-controls')
 by['navi']=shell('navi','NAVI STATUS','Current Form / Crosses / Practice',tabs('naviTab',[('FORMS','forms'),('STATS & BUGS','stats'),('PRACTICE','practice')]),box(*forms,visibleIf='$naviOverview',cl='workspace-stack'),box(*rest,visibleIf='$naviStatsTab',cl='workspace-stack'),practice)
 # Keep already-purposeful battle/Customizer workspaces, add clear illustrated headers.
 for name,p in list(by.items()):
  if name in ['status','home','mission','requests','request','folder','library','inventory','pa','navi','analysis','atlas','shops','map','optimizer']:continue
  children=p['child']['children']
  if children and children[0].get('class')=='page-heading':
   original=children[0];children[0]=box(icon('$pageIcon','workspace-icon'),original,nav('‹ APPS','home'),typ='row',cl='workspace-head')
 # Summaries are visual gauges; detailed records remain readable ledgers.
 coll=by['progress']['child']['children']
 coll[1] = box(text('CHIP LIBRARY','eyebrow'),listing('collection',box(icon('$libraryIcon','workspace-icon'),box(text('{label}','metric-label'),text('{value}','metric-number'),cl='grow'),typ='row',cl='collection-meter'),cl='collection-meters'),cl='collection-dashboard')
 journal=by['session']['child']['children'];journal[2]=box(text('RECENT ACTIVITY','eyebrow'),listing('sessionLog',box(text('◆','timeline-dot'),box(text('{label}','row-label'),text('{value}','note'),text('{note}','micro'),cl='grow'),typ='row',cl='timeline-event'),'No changes observed yet.'),cl='timeline')
 # Settings explicitly separate visual preferences from game-changing controls.
 settings=by['about']['child']['children'];settings.insert(1,box(text('GAME CONTROLS','eyebrow'),action('GAME CONTROLS: {controlsLabel}','toggle',['controlsEnabled']),dict(type='button',text='GBA-DUO PERMISSION: {_writePermLabel}',onClick={'call':'writePermission'},**{'class':'small-button'}),text('Controls start enabled. Grant GBA-Duo permission to use them. Actions run only when tapped and only while MegaMan is free in the field.','note'),text('{controlMessage}','control-feedback'),cl='control-settings'))
 for node in settings:
  if node.get('class')=='panel' and node.get('children',[{}])[0].get('text')=='THIS BUILD':node['children'][1]['text']='Tap-only game controls are available. No background writes, automatic cheats, story-flag changes or direct save-file writes.'
 # Selected tabs need the same visible treatment throughout.
 for p in by.values():
  def visit(n):
   if isinstance(n,dict):
    if n.get('class')=='data-list':n['class']='data-list ledger-list'
    for v in n.values():visit(v)
   elif isinstance(n,list):
    for v in n:visit(v)
  visit(p)
 return [by[p['name']] for p in pages]+[by['map'],by['optimizer']]
