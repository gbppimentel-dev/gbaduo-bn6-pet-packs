-- Base terrain decoded from the owner's ROM, with live field actors and pickup state.
local C=pack.require('core');local M={}
local function fixed(a)local v=mem.u32(a);if v>=0x80000000 then v=v-0x100000000 end;return v/65536 end
local function project(x,y,z,w,h)return x+y+w/2,(y-x)/2-z+h/2 end
function M.render(s,u,out)
 out.mapArea=s.location;out.mapZoomLabel=string.format('%.1f×',tonumber(u.mapZoom)or 1);out.mapNPCLabel=u.mapShowNPCs~=false and'NPCS ON'or'NPCS OFF';out.mapItemLabel=u.mapShowItems~=false and'ITEMS ON'or'ITEMS OFF';out.mapObjectLabel=u.mapShowObjects~=false and'OBJECTS ON'or'OBJECTS OFF';out.mapAvailable=false;out.mapPins={};out.mapPoints={};out.mapMessage='A live field map is available outside battles and game menus.'
 local key=string.format('%02x-%02x',s.group,s.area);local def=(C.cfg.mapAssets or {})[key]
 if not def then out.mapMessage='No verified background for this area yet.';return end
 if s.mode~=4 or s.submode~=4 then return end
 if mem.u32(0x0200be78)~=def.descriptor then out.mapMessage='Waiting for the current area to finish loading.';return end
 local player=mem.u32(s.gs+24)
 if not C.ram(player)or player+0xc8>0x02040000 or (mem.u8(player)&1)==0 then return end
 out.mapAvailable=true;out.mapMessage='Base Terrain / Live Player, NPCs And Objects';out.mapArea=s.location
 local scale=math.min(480/def.w,220/def.h);local dx=(480-def.w*scale)/2;local dy=(220-def.h*scale)/2
 out.mapImage='asset:maps/'..def.file;out.mapImageLeft=dx/480*100;out.mapImageTop=dy/220*100;out.mapImageWidth=def.w*scale/480*100;out.mapImageHeight=def.h*scale/220*100
 local pins,points={},{};local liveItems={};local nNPC,nItems,nGates,nObjects=0,0,0,0
 local function pin(id,label,kind,x,y,z,note,ghost,artKind)
  local px,py=project(x,y,z,def.w,def.h)
  if px<0 or py<0 or px>def.w or py>def.h then return end
  local colors={player='#15e9d0',npc='#e3f0ff',item='#ffd642',locked='#e8a4ff',gate='#ff9776',object='#9fbbda',site='#8a94a6'}
  local icon=kind=='player' and C.gameArt('mega')or('asset:map-pin-'..(artKind or kind)..'.png')
  local p={id=id,label=label,kind=kind,icon=icon,color=colors[kind],player=kind=='player',x=(dx+px*scale)/480*100,y=(dy+py*scale)/220*100,note=note or'',value=string.format('X %.0f / Y %.0f / Z %.0f',x,y,z),ghost=ghost==true,selected=tostring(u.mapSelected)==id}
  pins[#pins+1]=p;if kind~='player'then points[#points+1]=p end
 end
 local px,py,pz=fixed(player+28),fixed(player+32),fixed(player+36);pin('player','Your Position','player',px,py,pz,'Live player-object coordinates')
 out.mapPosition=string.format('X %.0f / Y %.0f / Z %.0f',px,py,pz)
 for i=0,15 do
  local a=0x020057b0+i*0xd8
  if (mem.u8(a)&3)==3 then
   local flags=mem.u32(a+0x60);local isData=(flags&0xc00)==0xc00;local md=mem.u16(a+0x90)
   local kind=(C.cfg.mysteryTypes or {})[md]
   if isData and kind then
    liveItems[md]=true;nItems=nItems+1
    if u.mapShowItems~=false then local locked=kind==3;pin('data'..md,locked and'Purple Mystery Data'or(kind==5 and'Green Mystery Data'or'Blue Mystery Data'),locked and'locked'or'item',fixed(a+0x24),fixed(a+0x28),fixed(a+0x2c),locked and('Live / Unlocker required / Owned '..C.item(133))or'Live pickup / Disappears when no longer active',false,kind==5 and'green'or nil)end
   else
    nNPC=nNPC+1;if u.mapShowNPCs~=false then pin('npc'..i,'NPC '..string.format('%02d',i+1),'npc',fixed(a+0x24),fixed(a+0x28),fixed(a+0x2c),(mem.u32(a+0x60)&1)~=0 and'Interaction disabled by the game'or'Live visible NPC')end
   end
  end
 end
 if u.mapShowItems~=false then
  local states=C.ptr(0x70)
  for _,site in ipairs((C.cfg.mysterySites or {})[key]or{})do
   if not liveItems[site.flag]then
    local idx=states and mem.u8(states+(site.flag-0x1400)*2)or 0;local c=site.places[idx+1]or site.places[1]
    if c then pin('site'..site.flag,'Mystery Data Site','site',c[1],c[2],c[3],'Not active / May be collected or not yet spawned',true)end
   end
  end
 end
 for i=0,55 do
  local a=0x02011ee0+i*0x78
  if (mem.u8(a)&3)==3 then
   local id=mem.u32(a+4);local name=(C.cfg.objectNames or {})[id];local gate=name and(name:find('Gate',1,true)or name:find('Barrier',1,true));nObjects=nObjects+1;if gate then nGates=nGates+1 end
   if u.mapShowObjects~=false then pin('object'..i,name or('Map Object '..string.format('%02d',i+1)),gate and'gate'or'object',fixed(a+12),fixed(a+16),fixed(a+20),gate and'Visible gate / Lock state is not verified'or('Live object / Type '..string.format('%02X',id)))end
  end
 end
 out.mapPins,out.mapPoints=pins,points;out.mapCounts=nNPC..' NPCs / '..nItems..' Active Pickups / '..nGates..' Known Gates'
 out.mapSelected={label='Select A Pin',note='Tap A Map Icon Or A Point Below For Details',value=out.mapPosition}
 for _,p in ipairs(pins)do if p.id==tostring(u.mapSelected)then out.mapSelected=p;break end end
 out.mapNPCLabel=u.mapShowNPCs~=false and'NPCS ON'or'NPCS OFF';out.mapItemLabel=u.mapShowItems~=false and'ITEMS ON'or'ITEMS OFF';out.mapObjectLabel=u.mapShowObjects~=false and'OBJECTS ON'or'OBJECTS OFF'
end
return M
