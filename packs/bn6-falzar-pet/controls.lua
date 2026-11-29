-- Tap-only RAM controls. No update-time writes, scripts, flags, currency or save edits.
local C=pack.require('core');local F=pack.require('features');local G={};local original=nil
local function reply(message) return {set={controlMessage=message}} end
local function integer(n) n=tonumber(n);return n and n==math.floor(n) and n or nil end
function G.guard(u)
 if u.controlsEnabled==false then return nil,'Enable Game Controls in Settings first.' end
 for i=1,4 do if mem.u8(0x080000ab+i)~=string.byte(C.cfg.code,i) then return nil,'Unsupported ROM.' end end
 if mem.u8(0x080000bc)~=0 then return nil,'Unsupported ROM revision.' end
 local s=C.snapshot();if not s or s.mode~=4 or s.submode~=4 or s.naviId~=0 then return nil,'Return to the field as MegaMan first.' end
 local chat,cut=C.ptr(0x2c),C.ptr(0x10)
 if not chat or not cut or (mem.u32(0x02009f38)&0x80)~=0 then return nil,'Finish the conversation first.' end
 if mem.u32(cut+0x1c)~=0 then return nil,'Wait until the cutscene finishes.' end
 if #F.folder(s,s.equipped,false)~=30 then return nil,'Folder data is not ready.' end
 return s
end
local function write(method,address,value,message)
 if type(mem[method])~='function' then return reply('Game changes are unavailable in this host.') end
 local ok,why=mem[method](address,value)
 return reply(ok and message or ('Not changed: '..tostring(why or 'permission denied')))
end
function G.regular(u,folder,slot,id,code)
 local s,why=G.guard(u);if not s then return reply(why) end
 folder,slot,id=integer(folder),integer(slot),integer(id)
 if not folder or folder<0 or folder>=math.min(s.numFolders,2) or not slot or slot<0 or slot>29 then return reply('Choose an editable folder and chip.') end
 local rows=F.folder(s,folder,false);local c=rows[slot+1]
 if not c or c.id~=id or c.code~=code then return reply('The folder changed. Select the chip again.') end
 if c.kindId~=0 or c.mb>mem.u8(s.ns+9) then return reply('Choose a Standard chip within your Regular Memory limit.') end
 return write('write8',s.ns+46+folder,slot,c.name..' is now your Regular chip.')
end
function G.clearRegular(u,folder)
 local s,why=G.guard(u);if not s then return reply(why) end
 folder=integer(folder)
 if not folder or folder<0 or folder>=math.min(s.numFolders,2) then return reply('Choose an editable folder.') end
 return write('write8',s.ns+46+folder,255,'Regular chip cleared for Folder '..(folder+1)..'.')
end
function G.heal(u)
 local s,why=G.guard(u);if not s then return reply(why) end
 if s.hp>=s.maxHp then return reply('HP is already full.') end
 return write('write16',s.ns+64,s.maxHp,'Practice assist: field HP restored. No SubChip consumed.')
end
function G.buster(u,stat,delta)
 local s,why=G.guard(u);if not s then return reply(why) end
 stat,delta=integer(stat),integer(delta)
 if not stat or stat<1 or stat>3 or (delta~=1 and delta~=-1) then return reply('Invalid Buster control.') end
 local values={mem.u8(s.ns+1),mem.u8(s.ns+2),mem.u8(s.ns+3)}
 for _,v in ipairs(values) do if v>4 then return reply('Current Buster values are outside the practice range.') end end
 local nextValue=values[stat]+delta;if nextValue<0 or nextValue>4 then return reply('Buster levels range from 1 to 5.') end
 if not original or original.ns~=s.ns or s.frames<original.at then original={ns=s.ns,at=s.frames,values=values,expected={values[1],values[2],values[3]}} end
 local result=write('write8',s.ns+stat,nextValue,'Practice assist: '..({'Attack','Rapid','Charge'})[stat]..' set to '..(nextValue+1)..'.')
 if mem.u8(s.ns+stat)==nextValue then original.expected[stat]=nextValue end
 return result
end
function G.restoreBuster(u)
 local s,why=G.guard(u);if not s then return reply(why) end
 if not original or original.ns~=s.ns or s.frames<original.at then return reply('No Buster change from this session to restore.') end
 for i=1,3 do if mem.u8(s.ns+i)~=original.expected[i] then return reply('Stats changed elsewhere. Reopen NaviCust to recalculate them.') end end
 local result=write('write',s.ns+1,string.char(original.values[1],original.values[2],original.values[3]),'Original Buster levels restored.')
 if mem.u8(s.ns+1)==original.values[1] and mem.u8(s.ns+2)==original.values[2] and mem.u8(s.ns+3)==original.values[3] then original=nil end
 return result
end
return G
