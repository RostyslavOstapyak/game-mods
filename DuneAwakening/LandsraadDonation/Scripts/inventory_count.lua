-- Reflected count signatures before and after the December Quality parameter.
-- Unknown shapes fail before any debit/redeem; never retry a native mutation.
local M={}
local supported={GetNumberOfItemsInInventory=true,GetNumberOfItemsInBackpackInventory=true,
 GetNumberOfItemsInEquipmentInventory=true,GetNumberOfItemsInAbilityInventory=true}
function M.count(pawn,method,key)
 assert(supported[method],'Unsupported inventory count method.')
 local path='/Script/DuneSandbox.DuneCharacter:'..method
 local fn=StaticFindObject(path)
 assert(fn and fn:IsValid(),'Inventory count unavailable: '..method)
 local fields={}
 fn:ForEachProperty(function(p)fields[#fields+1]=p:GetFullName()end)
 local function field(i,kind,name)return fields[i]==kind..'Property '..path..':'..name end
 local legacy=#fields==2 and field(1,'Struct','InItemTemplateID') and field(2,'Int','ReturnValue')
 local quality=#fields==3 and field(1,'Struct','InItemTemplateID') and field(2,'Int','Quality') and field(3,'Int','ReturnValue')
 assert(legacy or quality,'Inventory count signature changed: '..method..' ['..table.concat(fields,', ')..']')
 local count
 if quality then count=pawn[method](pawn,key,-1) else count=pawn[method](pawn,key) end
 assert(type(count)=='number' and count%1==0 and count>=0 and count<=2147483647,'Invalid inventory count: '..method)
 return count
end
return M
