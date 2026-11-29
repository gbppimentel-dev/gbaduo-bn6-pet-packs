-- Small presentation models: meaningful states instead of raw debug labels.
local C=pack.require('core');local F=pack.require('features');local E={}
local icons={mission=4,requests=4,request=4,folder=0,library=2,chip=0,pa=2,analysis=0,inventory=1,progress=5,navicust=3,navi=3,battle=7,atlas=7,session=4,flags=5,tools=7,guide=2,about=6,home=6,map=7,optimizer=0}
function E.render(s,u,out,page)
 out.pageIcon=C.gameArt('menu'..(icons[page] or 3));out.folderIcon=C.gameArt('menu0');out.mailIcon=C.gameArt('menu4');out.itemIcon=C.gameArt('menu1');out.naviIcon=C.gameArt('menu3');out.libraryIcon=C.gameArt('menu2')
 out.controlsEnabled=u.controlsEnabled~=false;out.showFilters=u.showFilters~=false;out.controlsLabel=out.controlsEnabled and 'ENABLED' or 'OFF'
 out.controlMessage=u.controlMessage or (out.controlsEnabled and 'Choose a control. GBA-Duo permission is also required.' or 'Game Controls Are Off. Enable Them In Settings.')
 out.missionOverview=(u.missionTab or 'briefing')=='briefing';out.missionRequests=u.missionTab=='requests';out.missionSignals=u.missionTab=='signals'
 out.inventorySubs=(u.inventoryTab or 'subchips')=='subchips';out.inventoryKeys=u.inventoryTab=='keys';out.inventoryUpgrades=u.inventoryTab=='upgrades'
 out.naviOverview=(u.naviTab or 'forms')=='forms';out.naviStatsTab=u.naviTab=='stats';out.naviPractice=u.naviTab=='practice'
 if page=='mission' or page=='requests' or page=='request' then
  local active=out.activeRequests or {};out.activeJobCount=#active;out.missionLocation=s.location
  for _,r in ipairs(out.requests or {}) do r.icon=out.mailIcon;r.complete=r.value=='COMPLETE';r.report=r.value=='REPORT BACK' end
  if out.requestDetail then local v=out.requestDetail.value or '';out.requestAccepted=v=='ACTIVE' or v=='REPORT BACK' or v=='COMPLETE';out.requestGoal=v=='REPORT BACK' or v=='COMPLETE';out.requestComplete=v=='COMPLETE';out.requestStatus=v end
 end
 if page=='folder' or page=='library' then
  F.chipDetail(s,u,out)
  local selected=tonumber(u.chip) or 1
  for _,r in ipairs(out.folder or out.library or {}) do r.selected=page=='folder' and r.slot==(tonumber(u.folderSlot) or 0) or (page=='library' and r.id==selected) end
  local idx=math.floor(C.clamp(tonumber(u.folder) or s.equipped,0,2));out.selectedFolder=idx
  local slot=math.floor(C.clamp(tonumber(u.folderSlot) or 0,0,29));out.selectedSlot=slot
  local rows=F.folder(s,idx,false);local row=rows[slot+1]
  if page=='folder' and row then
   if tonumber(u.chip)~=row.id or u.chipCode~=row.code then local copy=C.copy(u);copy.chip=row.id;copy.chipCode=row.code;F.chipDetail(s,copy,out) end
   out.regularChipId=row.id;out.regularChipCode=row.code;out.regularLabel=row.reg and 'REGULAR CHIP' or 'SET AS REGULAR'
  end
 end
 if page=='pa' then
  for _,r in ipairs(out.paRecipes or {}) do r.icon=C.art(r.artId or r.id,true);r.ready=r.value=='FOLDER READY';r.recorded=r.state=='RECORDED' end
 end
 if page=='shops' then
  for _,r in ipairs(out.shopRows or {}) do r.icon=r.kind==2 and C.art(r.id,false) or out.itemIcon end
 end
 if page=='inventory' then
  local descriptions={'Recover 50 HP','Restore all HP','Reduce weak-virus encounters','Ignore one mystery-data trap','Seek the last virus formation','Open a locked mystery data'}
  for i,r in ipairs(out.subchips or {}) do r.description=descriptions[i] or '';r.icon=out.itemIcon;r.hasStock=(r.qty or 0)>0 end
 end
 -- Every tab communicates the selected state; no CSS-expression tricks required.
 for _,key in ipairs({'missionTab','inventoryTab','naviTab','fusionMode','libMode','folder','shopMode'}) do
  local default=({missionTab='briefing',inventoryTab='subchips',naviTab='forms',fusionMode='cross',libMode='all',folder=s.equipped,shopMode='missing'})[key]
  out['selected_'..key..'_'..tostring(u[key] or default)]=true
 end
end
return E
