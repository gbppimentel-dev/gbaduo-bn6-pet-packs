-- Read-only context selection. It changes the Now screen, never the page being browsed.
local C=pack.require('core');local F=pack.require('features');local T=pack.require('textvm');local A={}
local previous,start,recap,sequence=nil,nil,nil,0
local function signed(n) return string.format('%+d',n) end
function A.observe(s)
 if previous and s.frames<previous.frames then start=nil;recap=nil;previous=nil end
 if s.battle and (not previous or not previous.battle) then
  local live={};if not previous then F.battle(s,{},live) end
  sequence=sequence+1;start={frames=s.frames,hp=previous and previous.hp or live.battleHp,zenny=s.zenny,bugfrags=s.bugfrags,id=sequence};recap=nil
 elseif not s.battle and previous and previous.battle and start then
  recap={at=s.frames,id=start.id,started=start.frames,zenny=start.zenny,bugfrags=start.bugfrags,hp=start.hp};start=nil
 end
 previous={frames=s.frames,battle=s.battle,hp=s.hp}
end
function A.recapId() return recap and recap.id or 0 end
function A.art(s,page,out)
 out.versionBeastArt=C.gameArt(C.cfg.version=='Gregar' and 'form11' or 'form12')
 out.activeFormArt=C.gameArt(s.naviId==0 and 'form0' or ('navi'..s.naviId))
 out.currentFormLabel=s.naviId==0 and 'Normal' or 'Link Navi'
 out.megaPortrait=C.gameArt('mega');out.operatorPortrait=C.gameArt('lan')
 out.naviPortrait=s.naviId==0 and out.megaPortrait or C.art(s.naviId==11 and 224 or (227+(s.naviId-1)*3),true)
 out.gameFolder=C.gameArt('menu0');out.gameMail=C.gameArt('menu4');out.gameNavi=C.gameArt('menu3');out.gameBook=C.gameArt('menu2')
 if page=='home' then
  local keys={mission=4,requests=4,atlas=7,folder=0,library=2,analysis=0,inventory=5,progress=2,navicust=3,navi=3,battle=7,session=4,flags=5,tools=7,guide=2,about=6,shops=1,map=7,optimizer=0}
  out.appArt={};for k,v in pairs(keys) do out.appArt[k]=C.gameArt('menu'..v) end
  out.appArt.pa=C.gameArt('menu2')
 end
end
function A.render(s,u,out)
 out.contextActions={};out.nowShopRows={};out.nowRecapRows={};out.nowAlert=false
 out.nowHp=s.hp;out.nowMaxHp=s.maxHp;out.nowForm='';out.nowBeast='';out.nowGaugeLabel=''
 local shop=s.mode==4 and s.submode==0x20
 local vendor=shop and mem.u8(0x02011c14) or -1
 if vendor>18 then shop=false end
 local mode='field'
 local requestId=nil
 for id=0,24 do if C.flag(0x1be0+id) and C.flag(0x1c60+id) and not C.flag(0x1c20+id) then requestId=id;break end end
 if s.battle then mode='battle'
 elseif shop then mode='shop'
 elseif s.hp*4<=s.maxHp then mode='recovery'
 elseif recap and s.frames-recap.at<=600 and tonumber(u.dismissRecap)~=recap.id then mode='recap'
 elseif requestId then mode='request' end
 out.contextMode=mode;out.contextLabel=({field='Exploration',battle='Battle Link',shop='At The Shop',recap='Back In The Field',recovery='Low HP',request='Request Update'})[mode]
 out.showNowHero=mode~='shop';out.nowCompact=mode=='battle' or mode=='recap'
 out.nowBattle=mode=='battle';out.nowShop=mode=='shop';out.nowRecap=mode=='recap'
 out.nowBrief=mode=='field' or mode=='request' or mode=='recovery'
 out.nowAlert=mode=='recovery';out.nowRequest=mode=='request'
 out.nowHpLabel='Field HP';out.nowTitle='Next Objective';out.nowSubtitle='Advice From Your Navi';out.nowBody=''
 local function command(label,caption,page,icon,request)
  out.contextActions[#out.contextActions+1]={label=label,caption=caption,page=page,icon=icon,request=request or 0,primary=#out.contextActions==0,shopMode=(mode=='shop' and page=='shops') and 'current' or ((mode=='recovery' and page=='shops') and 'recovery' or 'all'),currentShop=vendor}
 end
 if mode=='battle' then
  F.battle(s,u,out);out.nowHp=out.battleHp;out.nowMaxHp=out.battleMaxHp;out.hp=out.battleHp;out.maxHp=out.battleMaxHp
  out.nowHpLabel='Battle HP';out.nowForm=out.form;out.nowBeast='Beast Turns: '..out.beastTurns;out.nowGaugeLabel=C.percent(out.customGauge,0x4000)..' / Custom Gauge'
  out.currentFormLabel=s.naviId==0 and out.form or 'Link Navi'
  command('Battle Details','Form & Status','battle',out.gameNavi)
  command('Folder','Current Loadout','folder',out.gameFolder)
 elseif mode=='shop' then
  out.nowTitle=vendor==18 and 'Chip Order' or 'Shop Assistant'
  out.nowDirectShop=vendor<18;out.nowChipOrder=vendor==18
  out.nowSubtitle='Current Vendor';out.nowBody='Your Wallet: '..s.zenny..' Z / '..s.bugfrags..' BF'
  if vendor<18 then
   local tmp={};F.shops(s,{shopMode='current',currentShop=vendor},tmp)
   local rows=tmp.shopRows or {}
   local function rank(x) return x.quantity==0 and 4 or (x.missing and 0 or (x.affordable and 1 or 2)) end
   table.sort(rows,function(a,b) if rank(a)~=rank(b) then return rank(a)<rank(b) end;return a.price<b.price end)
   for i=1,math.min(4,#rows) do
    local r=C.copy(rows[i]);r.icon=r.kind==2 and C.art(r.id,false) or C.gameArt('menu'..(r.kind==1 and 1 or 3))
    r.page=r.kind==2 and 'chip' or (r.kind==1 and 'inventory' or 'navicust')
    r.budget=r.blocked and 'MegaMan Required' or (r.affordable and 'Budget Fits' or (r.quantity==0 and 'Sold Out' or (r.quantity<0 and 'Stock Unavailable' or ('Need '..math.max(0,r.price-(r.currency==1 and s.bugfrags or s.zenny))..(r.currency==1 and ' BF' or ' Z')))))
    r.tag=r.kind==2 and (r.missing and 'Missing Chip' or 'Registered Chip') or (r.kind==1 and 'Item' or 'Program')
    out.nowShopRows[#out.nowShopRows+1]=r
   end
  end
  if vendor<18 then
   command('All Shop Offers','Prices & Stock','shops',C.gameArt('menu1'));command('Library','Check Your Collection','library',out.gameBook)
  else
   command('Library','Check Missing Chips','library',out.gameBook);if s.group>=128 and (C.cfg.mapAssets or {})[string.format('%02x-%02x',s.group,s.area)] then command('Live Map','Scan This Area','map',C.gameArt('menu7'))else command('Folder','Your Battle Loadout','folder',out.gameFolder)end
  end
 elseif mode=='recap' then
  out.nowTitle='Battle Recap';out.nowSubtitle='Changes Since Battle Link Began'
  out.nowRecapRows={{label='HP',value=signed(s.hp-recap.hp),note='Current: '..s.hp..' / '..s.maxHp},
   {label='Zenny',value=signed(s.zenny-recap.zenny),note='Wallet Change'},
   {label='BugFrags',value=signed(s.bugfrags-recap.bugfrags),note='Wallet Change'}}
  out.nowBody='Continue your mission, or check your supplies before the next fight.'
  command('Deck Builder','Review Your Loadout','optimizer',out.gameFolder)
  command('Inventory','Check Supplies','inventory',C.gameArt('menu1'))
 elseif mode=='recovery' then
  out.nowTitle='Recovery Recommended';out.nowSubtitle='HP At 25% Or Below'
  out.nowBody='MiniEnrg × '..C.item(128)..'   /   FullEnrg × '..C.item(129)..'\nOpen SubChips in the game to use an item.'
  command('Supplies','Your SubChip Stock','inventory',C.gameArt('menu1'))
  command('Shop Scout','Find Recovery Items','shops',C.gameArt('menu5'))
 elseif mode=='request' then
  out.nowTitle='Ready To Report Back';out.nowSubtitle=T.read(C.cfg.requestNames,requestId,s,true,true)
  out.nowBody='Your objective is complete. Review the client and task, then report back in the game.'
  command('Request Brief','Client & Task','request',out.gameMail,requestId)
  command('All Requests','Your Job Board','requests',out.gameMail)
 else
  local hint,ok=T.hint(s)
  out.nowBody=(ok and hint~='') and hint or 'Press L in the game for your Navi’s advice, or open Mission Control to inspect the available briefing.'
  out.nowBody=out.nowBody:gsub('%s+',' ')
  -- Never clip quest instructions mid-sentence. Long advice stays on its dedicated page.
  if #out.nowBody>160 then out.nowBody='Your Navi has a longer briefing. Open Mission Control to read the full advice for this area.' end
 end
 out.nowAlert=out.nowHp*4<=out.nowMaxHp
 out.nowContextActions=#out.contextActions>0
 out.nowQuickActions={
  {label='ChipFolder',menu='folder',icon=out.gameFolder},
  {label='SubChip',menu='subchip',icon=C.gameArt('menu1')},
  {label='Navi',menu='navi',icon=out.gameNavi},
  {label='Save',menu='save',icon=C.gameArt('menu7')}}
 out.gameMenuMessage=u.gameMenuMessage or 'Game Menus / Save Opens The In-Game Confirmation'
 out.nowHpPercent=C.percent(out.nowHp,out.nowMaxHp)
end
return A
