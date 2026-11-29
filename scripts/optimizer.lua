-- Owned-chip folder planner. Planning is read-only; apply is an explicit tap.
local C=pack.require('core');local F=pack.require('features');local G=pack.require('controls')
local O={};local job,plan,undo=nil,nil,nil;local attempted=false;local message='Open this page to scan your chips.'
local function integer(v) v=tonumber(v);return v and v==math.floor(v) and v or nil end
local function result(s) message=s;return {set={optimizerMessage=s}} end
local function key(id,code)return id*32+code end
local function copyLimit(c) return c.kindId==0 and math.max(1,math.min(5,6-math.floor(c.mb/10))) or 1 end
local function legalId(id)for _,r in ipairs(C.cfg.legalRanges)do if id>=r[1] and id<=r[2]then return true end end;return false end
local function state(s,target)
 local p=C.ptr(0x4c);local marker=C.ptr(0x7c)
 if not p or not marker or p+321*12>0x02040000 then return nil end
 local old=F.folder(s,target,false);if #old~=30 then return nil end
 return {pack=p,marker=marker,stock=mem.read(p,321*12),folder=mem.read(s.folders+target*60,60),mega=mem.u8(s.ns+11),giga=mem.u8(s.ns+12),regMem=mem.u8(s.ns+9),reg=mem.u8(s.ns+46+target),tag1=mem.u8(s.ns+86+target*2),tag2=mem.u8(s.ns+87+target*2),equipped=s.equipped,rows=old,target=target,ns=s.ns,folders=s.folders}
end
local function same(a,b)return a and b and a.stock==b.stock and a.folder==b.folder and a.mega==b.mega and a.giga==b.giga and a.regMem==b.regMem and a.reg==b.reg and a.tag1==b.tag1 and a.tag2==b.tag2 and a.pack==b.pack and a.ns==b.ns and a.folders==b.folders end
local function quality(c,style)
 local power=c.power>0 and c.power<10000 and math.min(c.power,500) or 0
 local heal=tonumber(c.name:match('Recov(%d+)')) or 0
 local support=c.name:find('Invis',1,true) or c.name:find('AreaGrab',1,true) or c.name:find('Barrier',1,true) or c.name:find('AntiDmg',1,true) or c.name:find('FullCust',1,true)
 local score=power+(c.kindId==1 and 35 or (c.kindId==2 and 60 or 0))
 if heal>0 then score=style=='survival' and 95+heal*.25 or (style=='power' and 25+heal*.05 or 65+heal*.15) end
 if support then score=style=='power' and 55 or 105 end
 if c.name:find('Atk+',1,true) then score=75 end
 return math.max(5,score),heal>0,support~=nil
end
function O.start(u,style,target)
 attempted=true
 local s=C.snapshot();if not s then return result('Start a game session first.') end
 target=integer(target) or (s.numFolders>=2 and (s.equipped==0 and 1 or 0) or 0)
 if target<0 or target>=math.min(s.numFolders,2)then return result('That editable folder is not unlocked.') end
 style=({balanced=true,power=true,survival=true})[style] and style or 'balanced'
 local snap=state(s,target);if not snap then return result('Owned chip data is not ready.') end
 local existing={};for _,c in ipairs(snap.rows)do local code=c.code=='*' and 26 or string.byte(c.code)-65;local k=key(c.id,code);existing[k]=(existing[k]or 0)+1 end
 job={snap=snap,target=target,style=style,nextId=1,pool={},existing=existing,weights={},phase='scan',results={},at=s.frames};plan=nil
 return result('Scanning owned chips…')
end
local function build(j,focus)
 local candidates={};for _,r in ipairs(j.pool)do candidates[#candidates+1]=r end
 table.sort(candidates,function(a,b)local aa=a.score+(a.code==focus and 75 or (a.code==26 and 65 or 0));local bb=b.score+(b.code==focus and 75 or (b.code==26 and 65 or 0));if aa~=bb then return aa>bb end;return a.k<b.k end)
 local rows,counts,used,classes={}, {}, {}, {[0]=0,[1]=0,[2]=0}
 local function add(r,n)
  local max=math.min(n,r.qty-(used[r.k]or 0),copyLimit(r.chip)-(counts[r.id]or 0),30-#rows)
  if r.chip.kindId==1 then max=math.min(max,j.snap.mega-classes[1])elseif r.chip.kindId==2 then max=math.min(max,j.snap.giga-classes[2])end
  for _=1,math.max(0,max)do rows[#rows+1]={id=r.id,code=r.code,k=r.k,chip=r.chip,score=r.score};counts[r.id]=(counts[r.id]or 0)+1;used[r.k]=(used[r.k]or 0)+1;classes[r.chip.kindId]=classes[r.chip.kindId]+1 end
  return math.max(0,max)
 end
 -- Keep any copies that cannot be returned to a 99-copy Pack slot.
 for _,r in ipairs(candidates)do if r.qty>99 then add(r,r.qty-99)end end
 local heals=j.style=='survival' and 5 or(j.style=='power' and 1 or 2);local supports=j.style=='power' and 1 or 2
 for _,r in ipairs(candidates)do if r.heal and heals>0 then heals=heals-add(r,heals)end end
 for _,r in ipairs(candidates)do if r.support and supports>0 then supports=supports-add(r,1)end end
 for _,r in ipairs(candidates)do if #rows<30 then add(r,30-#rows)end end
 if #rows~=30 then return nil end
 local codes,score,dominant={},0,0;for _,r in ipairs(rows)do score=score+r.score;codes[r.code]=(codes[r.code]or 0)+1 end
 local distinct=0;for code,n in pairs(codes)do if code~=26 then distinct=distinct+1;dominant=math.max(dominant,n)end end
 score=score-distinct*70+dominant*12+(codes[26]or 0)*12
 return {rows=rows,used=used,score=math.floor(score),codes=distinct,stars=codes[26]or 0,mega=classes[1],giga=classes[2],focus=focus}
end
function O.tick(s,u,out)
 if not job and not plan and not attempted then O.start(u,u.optimizerStyle,u.optimizerTarget)end
 if job then
  if s.frames<job.at then job=nil;message='Game time rolled back. Rescan your chips.'
  elseif not same(job.snap,state(s,job.target))then job=nil;message='Inventory or folder changed. Tap Rescan & Build.'
  elseif job.phase=='scan' then
   for id=job.nextId,math.min(320,job.nextId+47)do
    if legalId(id)then
     local c=C.chip(id);if c.kindId<=2 then
      local valid=mem.u8(job.snap.marker+id)==(mem.u8(0x020008a0+id)~C.cfg.packKey)
      for slot=0,3 do local code=mem.u8(C.cfg.chips+id*44+slot)
       if code<=26 then
        local k=key(id,code);local raw=job.snap.stock:byte(id*12+slot+1);local qty=(valid and raw<=99 and raw or 0)+(job.existing[k]or 0)
        if qty>0 then local score,heal,support=quality(c,job.style);job.pool[#job.pool+1]={id=id,code=code,k=k,qty=qty,stock=valid and raw or 0,stockSlot=slot,chip=c,score=score,heal=heal,support=support};job.weights[code]=(job.weights[code]or 0)+math.min(qty,copyLimit(c))*score end
       end
      end
     end
    end
   end
   job.nextId=job.nextId+48;message='Scanning chips '..math.min(320,job.nextId-1)..' / 320'
   if job.nextId>320 then
    local focus={};for code,weight in pairs(job.weights)do if code~=26 then focus[#focus+1]={code=code,weight=weight}end end
    table.sort(focus,function(a,b)if a.weight~=b.weight then return a.weight>b.weight end;return a.code<b.code end)
    job.focus={};for i=1,math.min(4,#focus)do job.focus[#job.focus+1]=focus[i].code end
    if #job.focus==0 then job.focus={0}end;job.phase='build';job.nextFocus=1
   end
  else
   local candidate=build(job,job.focus[job.nextFocus]);if candidate then job.results[#job.results+1]=candidate end
   job.nextFocus=job.nextFocus+1;message='Comparing code-focused loadouts…'
   if job.nextFocus>#job.focus then
    table.sort(job.results,function(a,b)return a.score>b.score end)
    local best=job.results[1]
    if best then
     best.snap=job.snap;best.pool=job.pool;best.style=job.style;best.target=job.target;best.created=s.frames;best.original=job.existing
     local changes=0;for k,n in pairs(best.used)do changes=changes+math.max(0,n-(job.existing[k]or 0))end;best.changes=changes
     plan=best;message=changes==0 and 'Your owned pool offers the same chip mix. The preset can still be saved.' or 'Proposed loadout ready. Review it, then choose Save Preset or Save & Equip.'
    else message='Not enough legal owned chips for a 30-chip folder. Your game was not changed.'end
    job=nil
   end
  end
 end
 out.optimizerBusy=job~=nil;out.optimizerReady=plan~=nil;out.optimizerMessage=message;out.optimizerRows={};out.optimizerTarget=job and job.target or (plan and plan.target or 0)
 out.optimizerTargetLabel='Folder '..(out.optimizerTarget+1);out.optimizerStyle=job and job.style or(plan and plan.style or'balanced')
 out.optimizerSummary=plan and (plan.codes..' Letter Codes / '..plan.stars..' Wildcards / '..plan.changes..' Replacements')or'Owned Chips Only / No Game Changes While Planning'
 out.optimizerCounts=plan and ('30 Chips / Mega '..plan.mega..' of '..plan.snap.mega..' / Giga '..plan.giga..' of '..plan.snap.giga)or'Scanning and comparing your current collection'
 if plan then
  out.optimizerStale=not same(plan.snap,state(s,plan.target))
  if out.optimizerStale then out.optimizerMessage='Inventory or folder changed. Rescan before saving.'end
  for i,r in ipairs(plan.rows)do out.optimizerRows[#out.optimizerRows+1]={slot=i,name=r.chip.name,code=C.code(r.code),kind=r.chip.kind,power=r.chip.powerText,icon=C.art(r.id,false)}end
 end
 out.optimizerUndo=undo~=nil
end
local function validPlan(p,s)
 if not p or #p.rows~=30 then return nil,'Build a preset first.'end
 if p.target>=math.min(s.numFolders,2)then return nil,'That folder is locked.'end
 local snap=state(s,p.target);if not same(p.snap,snap)then return nil,'Inventory or folder changed. Rescan first.'end
 local counts,classes,used={}, {[0]=0,[1]=0,[2]=0},{}
 for _,r in ipairs(p.rows)do
  if not legalId(r.id)or r.chip.kindId>2 then return nil,'Preset contains an unsupported chip.'end
  counts[r.id]=(counts[r.id]or 0)+1;used[r.k]=(used[r.k]or 0)+1;classes[r.chip.kindId]=classes[r.chip.kindId]+1
  if counts[r.id]>copyLimit(r.chip)then return nil,'Preset exceeds a chip copy limit.'end
 end
 if classes[1]>snap.mega or classes[2]>snap.giga then return nil,'Current Mega/Giga limits changed.'end
 for _,r in ipairs(p.pool)do if (used[r.k]or 0)>r.qty then return nil,'Not enough owned copies.'end end
 return snap
end
local function metadata(snap,rows)
 local function find(oldIndex,exclude)
  local old=snap.rows[oldIndex+1];if not old then return 255 end
  for i,r in ipairs(rows)do if i-1~=exclude and r.id==old.id and C.code(r.code)==old.code then return i-1 end end
  return 255
 end
 local reg=find(snap.reg);if reg~=255 and rows[reg+1].chip.mb>snap.regMem then reg=255 end
 local t1=find(snap.tag1);local t2=find(snap.tag2,t1);if t1==255 or t2==255 then t1,t2=255,255 end
 return reg,t1,t2
end
local function transact(changes)
 local bytes=0;for _,c in ipairs(changes)do bytes=bytes+#c.before end
 if bytes*2>256 then return false,'Write plan exceeds the host budget.'end
 local applied={}
 for _,c in ipairs(changes)do
  local ok,why=mem.write(c.address,c.after)
  if not ok then
   local restored=true;for i=#applied,1,-1 do local old=applied[i];if not mem.write(old.address,old.before)then restored=false end end
   return false,tostring(why or'permission denied')..(restored and' / previous writes restored' or' / restore failed; use Before pack changes')
  end
  applied[#applied+1]=c
 end
 return true
end
function O.apply(u,equip)
 local s,why=G.guard(u);if not s then return result(why)end
 local snap,reason=validPlan(plan,s);if not snap then return result(reason)end
 local changes={};local function add(address,before,after)if before~=after then changes[#changes+1]={address=address,before=before,after=after}end end
 -- All validation happens before the first write. The Pack and folder conserve ownership.
 for _,r in ipairs(plan.pool)do
  local count=r.qty-(plan.used[r.k]or 0)
  if count<0 or count>99 then return result('A Pack slot would overflow. Keep more of that chip and rebuild.')end
  if mem.u8(snap.marker+r.id)~=(mem.u8(0x020008a0+r.id)~C.cfg.packKey)then return result('Owned-chip integrity marker is unavailable. Reopen the game folder and rescan.')end
  add(snap.pack+r.id*12+r.stockSlot,string.char(r.stock),string.char(count))
 end
 local encoded={};for _,r in ipairs(plan.rows)do local v=r.id+(r.code<<9);encoded[#encoded+1]=string.char(v&255,v>>8)end
 add(s.folders+plan.target*60,snap.folder,table.concat(encoded))
 local reg,t1,t2=metadata(snap,plan.rows)
 add(s.ns+46+plan.target,string.char(snap.reg),string.char(reg));add(s.ns+86+plan.target*2,string.char(snap.tag1,snap.tag2),string.char(t1,t2))
 if equip==true then add(s.ns+45,string.char(s.equipped),string.char(plan.target))end
 if type(mem.write)~='function'then return result('This host cannot apply the preset.')end
 local ok,error=transact(changes);if not ok then return result('Preset not applied: '..error)end
 undo={changes=changes,ns=s.ns,folders=s.folders,at=s.frames};local target=plan.target;plan=nil
 return result('Saved to Folder '..(target+1)..(equip==true and' and equipped.'or'.')..' Use SAVE in the game to keep it after closing.')
end
function O.undo(u)
 local s,why=G.guard(u);if not s then return result(why)end
 if not undo or undo.ns~=s.ns or undo.folders~=s.folders or s.frames<undo.at then return result('No matching preset change to undo in this session.')end
 local reversed={}
 for _,c in ipairs(undo.changes)do if mem.read(c.address,#c.after)~=c.after then return result('Chips or folders changed since applying. Undo refused; rescan instead.')end;reversed[#reversed+1]={address=c.address,before=c.after,after=c.before}end
 local ok,error=transact(reversed);if not ok then return result('Undo not completed: '..error)end
 undo=nil;plan=nil;job=nil;return result('Previous folder and Pack counts restored. Save in the game to keep it.')
end
return O
