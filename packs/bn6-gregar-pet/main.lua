local C=pack.require('core');local F=pack.require('features');local A=pack.require('adaptive');local L=pack.require('link')
local E=pack.require('experience');local G=pack.require('controls');local M=pack.require('live_map');local O=pack.require('optimizer')
local lastUi,lastState={},nil
local ranges={shopPage={0,12},folder={0,2},libPage={0,40},libKind={-1,4},libCode={-1,26},libLetter={0,5},flagPage={0,361},atlasGroup={0,29},boost={0,100},hits={1,10}}
actions={}
function actions.bump(key,delta)
 local r=ranges[key];if not r then return end
 local def=key=='folder' and lastState and lastState.equipped or (key=='atlasGroup' and lastState and (lastState.group>=128 and lastState.group-128+7 or lastState.group) or (key=='hits' and 1 or 0))
 return {set={[key]=math.floor(C.clamp((tonumber(lastUi[key]) or def)+(tonumber(delta) or 0),r[1],r[2]))}}
end
function actions.cycle(key)
 local values={libKind={-1,0,1,2,4},libCode={-1,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26},libLetter={0,1,2,3,4,5}}
 local vs=values[key];if not vs then return end;local nextIndex=1;local current=tonumber(lastUi[key]) or vs[1]
 for i,v in ipairs(vs) do if v==current then nextIndex=i%#vs+1 end end
 return {set={[key]=vs[nextIndex],libPage=0}}
end
function actions.toggle(key)
 if key~='showLocked' and key~='autoBattle' and key~='synchro' and key~='weakness' and key~='controlsEnabled' and key~='showFilters' and key~='mapShowNPCs' and key~='mapShowItems' and key~='mapShowObjects' then return end
 return {set={[key]=lastUi[key]~=true}}
end
function actions.cycleLCD()
 local modes={classic='soft',soft='clean',clean='classic'}
 return {set={lcdMode=modes[lastUi.lcdMode] or 'soft'}}
end
function actions.resetLibrary() return {set={libMode='all',libKind=-1,libCode=-1,libLetter=0,libPage=0}} end
function actions.dismissRecap() return {set={dismissRecap=A.recapId()}} end
function actions.currentAtlas()
 if not lastState then return end
 local s=lastState;return {set={atlasGroup=s.group>=128 and s.group-128+7 or s.group}}
end
function actions.setRegular(folder,slot,id,code) return G.regular(lastUi,folder,slot,id,code) end
function actions.clearRegular(folder) return G.clearRegular(lastUi,folder) end
function actions.practiceHeal() return G.heal(lastUi) end
function actions.adjustBuster(stat,delta) return G.buster(lastUi,stat,delta) end
function actions.restoreBuster() return G.restoreBuster(lastUi) end
function actions.openGameMenu(name)return G.menu(lastUi,name)end
function actions.mapZoom(direction)
 local z=tonumber(lastUi.mapZoom)or 1
 return {set={mapZoom=direction==0 and 1 or C.clamp(direction==1 and z*1.5 or z/1.5,1,4)}}
end
function actions.buildDeck(style,target) return O.start(lastUi,style,target)end
function actions.saveDeck(equip) return O.apply(lastUi,equip==true)end
function actions.undoDeck()return O.undo(lastUi)end
local wasBattle=false;local previousPage='status'
function update(u)
 u=C.copy(u or {})
 for _,key in ipairs({'autoBattle','showLocked','controlsEnabled','showFilters','mapShowNPCs','mapShowItems','mapShowObjects','mapShowWarps'}) do if u[key]==nil then u[key]=true end end
 lastUi=u
 local lcd=u.lcdMode;if lcd~='soft' and lcd~='clean' then lcd='classic' end
 local out={lcdClassic=lcd=='classic',lcdSoft=lcd=='soft',lcdLabel=lcd:upper(),ready=false,waiting=true,location='OFFLINE',connection=C.cfg.version:upper()..' / USA',romIdentity=C.cfg.code..' / CRC32 '..C.cfg.crc32,
  autoBattleLabel=u.autoBattle==true and 'ON' or 'OFF',spoilerLabel=u.showLocked==true and 'REVEALED' or 'HIDDEN'}
 -- Refuse another region even if a user explicitly selects this pack through a fallback match.
 for i=1,4 do if mem.u8(0x080000ab+i)~=string.byte(C.cfg.code,i) then out.connection='ROM MISMATCH';return L.render(out,false) end end
 if mem.u8(0x080000bc)~=0 then out.connection='ROM REVISION MISMATCH';return L.render(out,false) end
 local s=C.snapshot();if not s then return L.render(out,true) end;lastState=s
 local equipped=F.folder(s,s.equipped,false)
 if #equipped~=30 then return L.render(out,true) end
 out.ready,out.waiting=true,false;out.location=s.location;out.navi=s.navi;out.hp,out.maxHp=s.hp,s.maxHp
 out.connection=s.battle and 'BATTLE LINK' or 'CONNECTED / '..C.cfg.version:upper()
 out.zenny,out.bugfrags=s.zenny,s.bugfrags
 local mins=math.floor(s.frames/3600);out.playtime=string.format('%02d:%02d',math.floor(mins/60),mins%60)
 out.attack,out.rapid,out.charge=mem.u8(s.ns+1)+1,mem.u8(s.ns+2)+1,mem.u8(s.ns+3)+1
 out.healthNote='FIELD / PET HP';out.folderSummary='Folder '..(s.equipped+1)..' Equipped / '..s.numFolders..' Unlocked'
 out.quickChapter=string.format('STORY %02X / %s',s.chapter,s.battle and 'BATTLE' or (s.group>=128 and 'CYBERWORLD' or 'REAL WORLD'))
 local page=u.page or 'status'
 out.navStatus=page=='status';out.navMission=page=='mission' or page=='requests' or page=='request';out.navApps=not out.navStatus and not out.navMission
 if page=='status' and s.battle then F.battle(s,u,out);out.hp,out.maxHp=out.battleHp,out.battleMaxHp;out.healthNote='LIVE BATTLE HP' end
 F.session(s,u,out)
 A.observe(s);A.art(s,page,out)
 if page=='status' then A.render(s,u,out) end
 if page=='mission' then F.mission(s,u,out)
 elseif page=='requests' or page=='request' then F.requests(s,u,out)
 elseif page=='folder' then
  local idx=math.floor(C.clamp(tonumber(u.folder) or s.equipped,0,2));out.folder=idx<s.numFolders and F.folder(s,idx,true) or {}
  out.folderViewLabel='Folder '..(idx+1)..(idx==s.equipped and ' / Equipped' or ' / Browse')
  out.folderNote='REG = Regular / TAG = Tag chip · Tap a row for details'
 elseif page=='analysis' then F.analysis(s,u,out)
 elseif page=='library' then F.library(s,u,out)
 elseif page=='chip' then F.chipDetail(s,u,out)
 elseif page=='inventory' then F.inventory(s,u,out)
 elseif page=='progress' then F.progress(s,u,out)
 elseif page=='navicust' then F.navicust(s,u,out)
 elseif page=='navi' then F.navi(s,u,out)
 elseif page=='battle' then F.battle(s,u,out)
 elseif page=='atlas' then F.atlas(s,u,out)
 elseif page=='flags' then F.flags(s,u,out)
 elseif page=='tools' then F.tools(s,u,out) end
 if page=='pa' then F.pa(s,u,out) end
 if page=='shops' then F.shops(s,u,out) end
 if page=='map' then M.render(s,u,out);F.atlas(s,u,out)end
 if page=='optimizer' then O.tick(s,u,out)end
 if u.autoBattle==true then
  if s.battle and not wasBattle then previousPage=page;out.ui={navigate='battle'}
  elseif not s.battle and wasBattle and page=='battle' then out.ui={navigate=previousPage} end
 end
 E.render(s,u,out,page)
 wasBattle=s.battle
 return out
end
