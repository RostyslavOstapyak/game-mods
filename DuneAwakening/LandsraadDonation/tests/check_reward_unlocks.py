from pathlib import Path
from lupa.lua54 import LuaRuntime

source = (Path(__file__).resolve().parents[1] / 'Scripts/reward_claim.lua').as_posix()
LuaRuntime().execute(r'''
local file=...
local function name(v)return {ToString=function()return v end}end
FName=name
local function array(rows)return {ForEach=function(_,cb)for i,r in ipairs(rows)do cb(i,{get=function()return r end})end end}end
local function valid(t)t.IsValid=function()return true end;return t end
function StaticFindObject(path)return valid({ForEachProperty=function(_,cb)
 for _,v in ipairs({'StructProperty InItemTemplateID','IntProperty Quality','IntProperty ReturnValue'})do
 local kind,key=v:match('(%S+) (%S+)');cb({GetFullName=function()return kind..' '..path..':'..key end})end
end})end
local realTime=os.time
local function test(mode)
 local now,queue,notify,response=100,{},nil,nil
 os.time=function()return math.floor(now)end
 local a,b={id='HouseA'},{id='HouseB'}
 local template=mode:find('swatch') and (mode=='swatch_moritani' and 'Moritani_Placeables_Swatch' or 'Spinette_Placeables_Swatch') or 'SolarisCoin'
 local function row(h,id,count)return {m_HouseName=name(h),m_ItemTemplateId={Name=name(id)},m_Amount=count}end
 local first=row(a.id,template,1)
 local other=row(b.id,'SolarisCoin',10)
 local extra=mode=='swatch_mixed' and row(a.id,'SolarisCoin',5) or nil
 local component={m_HouseRewards=array(extra and {first,extra,other} or {first,other}),m_ReceivedHouseRewards=array({})}
 if mode=='swatch_stale_record' then component.m_ReceivedHouseRewards=array({row(a.id,template,1)})end
 if mode=='swatch_unreadable_record' then component.m_ReceivedHouseRewards=nil end
 if not mode:find('swatch')then component.m_ReceivedHouseRewards=nil end
 local counts,sent={},{}
 local pawn={GetAddress=function()return 2 end,GetNumberOfItemsInInventory=function(_,key,q)
 assert(q==-1);assert(not key.Name:ToString():lower():match('_swatch$'),'Cosmetics must not query inventory');return counts[key.Name:ToString()]or 0 end}
 local pc={GetAddress=function()return 1 end,m_LandsraadCharacterComponent=component}
 local app={session=function()return {ok=true,controller=pc,pawn=pawn}end,find=function(_,v)return v end}
 function app:notify(_,cb)notify=cb;return {cancel=function()notify=nil end}end
 function app:defer(ms,cb)queue[#queue+1]={at=now+ms/1000,cb=cb}end
 StaticConstructObject=function(class)return valid({class=class})end
 FindAllOf=function()return {response}end
 pc.m_ActionHandler=valid({ServerPerformAction=function(_,payload)
  local action=payload.m_ActionMessage
  local h=action.m_HouseName:ToString()
  if action.class:find('GetHouseReward',1,true)then
   response=valid({GetAddress=function()return 3 end,m_Instigator=valid(pc),m_Rewards=array(h==a.id and (extra and {first,extra} or {first}) or {other})})
   notify(response)
  else
   sent[h]=(sent[h]or 0)+1
   if h==a.id then
    if mode~='ordinary_not_consumed' then component.m_HouseRewards=array({other})end
    if mode:find('swatch') and mode~='swatch_missing_record' and mode~='swatch_unreadable_record' then
     local received=mode=='swatch_foreign_record' and b.id or a.id
     component.m_ReceivedHouseRewards=array({row(received,template,1)})
    end
    if mode=='ordinary_success' or mode=='ordinary_not_consumed' then counts[template]=1 end
    if extra then counts.SolarisCoin=5 end
   else component.m_HouseRewards=array({});counts.SolarisCoin=(counts.SolarisCoin or 0)+10 end
  end
 end})
 local function drain()
  local limit=0
  while #queue>0 do
   limit=limit+1;assert(limit<300,'Unbounded polling')
   table.sort(queue,function(x,y)return x.at<y.at end)
   local task=table.remove(queue,1);now=task.at;task.cb()
  end
 end
 local claims=dofile(file).new(app,{read=function()return {claimed={}}end})
 assert(claims:claim(a)=='reward.processing')
 assert(claims:claim(a)=='reward.unconfirmed') -- duplicate click, never resubmit
 assert(not claims:read(b).canClaim) -- one operation at a time
 drain()
 local success=mode=='swatch_success' or mode=='swatch_moritani' or mode=='swatch_mixed' or mode=='ordinary_success'
 assert(claims:read(a).message==(success and 'reward.confirmed' or 'reward.unconfirmed'),mode)
 assert(sent[a.id]==1)
 local evidence=claims:read(a).verification[template]
 local expectedDelta=not mode:find('swatch') and ((mode=='ordinary_success' or mode=='ordinary_not_consumed') and 1 or 0) or nil
 assert(evidence.delta==expectedDelta,'Never fabricate inventory delta')
 if extra then assert(claims:read(a).verification.SolarisCoin.delta==5 and claims:read(a).verification.SolarisCoin.inventoryVerified)end
 if mode=='swatch_success' then
  assert(evidence.gameClaimed and not evidence.inventoryVerified and evidence.delivery=='cosmetic_unlock')
 end
 -- Simulate a newly offered reward after failure: the affected house stays fenced.
 if not success then
  component.m_HouseRewards=array(extra and {first,extra,other} or {first,other})
  assert(not claims:read(a).canClaim)
  assert(claims:claim(a)=='reward.unconfirmed' and sent[a.id]==1)
 end
 assert(claims:read(b).canClaim,'Unrelated house must remain claimable')
 assert(claims:claim(b)=='reward.processing');drain()
 assert(sent[b.id]==1 and claims:read(b).message=='reward.confirmed')
end
for _,mode in ipairs({'swatch_success','swatch_moritani','swatch_mixed','swatch_missing_record','swatch_foreign_record','swatch_stale_record','swatch_unreadable_record',
 'ordinary_success','ordinary_no_delivery','ordinary_not_consumed'})do test(mode)end
os.time=realTime
''', source)
print('PASS: ten reward/unlock scenarios via claim/read, no invented cosmetic delta or required inventory count, house-scoped fences, duplicate guards and next-house claims.')
