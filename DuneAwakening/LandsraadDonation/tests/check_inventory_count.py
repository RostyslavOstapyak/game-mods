from pathlib import Path
from lupa.lua54 import LuaRuntime

source = (Path(__file__).resolve().parents[1] / 'Scripts/inventory_count.lua').as_posix()
LuaRuntime().execute(r'''
local file=...
local api=dofile(file)
local modern,invalid=false,false
function StaticFindObject(path)
 return {IsValid=function()return true end,ForEachProperty=function(_,callback)
  local fields={'StructProperty InItemTemplateID'}
  if modern then fields[#fields+1]='IntProperty '..(invalid and 'UnknownFilter' or 'Quality') end
  fields[#fields+1]='IntProperty ReturnValue'
  for _,v in ipairs(fields)do
   local kind,key=v:match('(%S+) (%S+)')
   callback({GetFullName=function()return kind..' '..path..':'..key end})
  end
 end}
end
local calls=0
local pawn={}
for _,method in ipairs({'GetNumberOfItemsInInventory','GetNumberOfItemsInBackpackInventory',
 'GetNumberOfItemsInEquipmentInventory','GetNumberOfItemsInAbilityInventory'})do
 pawn[method]=function(self,key,...)
  calls=calls+1
  assert(self==pawn and key=='template')
  assert(select('#',...)==(modern and 1 or 0),'Wrong native argument count')
  if modern then assert((...)==-1,'Must count every quality') end
  return 17
 end
end
for _,version in ipairs({false,true})do
 modern=version
 for method in pairs(pawn)do assert(api.count(pawn,method,'template')==17)end
end
modern=true;invalid=true
local before=calls
assert(not pcall(api.count,pawn,'GetNumberOfItemsInInventory','template'))
assert(calls==before,'Unknown signatures must fail before invocation')
assert(not pcall(api.count,pawn,'RemoveItem','template'))
invalid=false
pawn.GetNumberOfItemsInInventory=function()return -1 end
assert(not pcall(api.count,pawn,'GetNumberOfItemsInInventory','template'))
''', source)
print('PASS: all four legacy/Quality count signatures, exact arity, unknown-shape refusal, invalid counts.')
