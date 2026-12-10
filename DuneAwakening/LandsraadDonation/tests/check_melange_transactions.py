import pathlib,sys,tempfile,shutil
from lupa.lua54 import LuaRuntime
source=pathlib.Path('.').resolve()
harness=pathlib.Path('tests/check_melange_transactions.lua').read_text(encoding='utf-8')
cases=['success','delayed_receipt','insufficient','loading','no_removal','partial','call_error','false_return','cycle_change','pawn_change','no_receipt']
for mode,modern in ((mode,modern)for mode in cases for modern in (False,True)):
 with tempfile.TemporaryDirectory()as temp:
  target=pathlib.Path(temp).resolve();(target/'Scripts').mkdir()
  shutil.copyfile(source/'Scripts/transaction_guard.lua',target/'Scripts/transaction_guard.lua')
  lua=LuaRuntime(unpack_returned_tuples=True);lua.execute('print=function()end')
  assert lua.execute(harness,str(target).replace('\\','/'),str(source).replace('\\','/'),mode,modern),mode
print('PASS: 22 legacy/Quality Melange transaction scenarios including delayed receipt; whole-item debit, verified count, no bank change and persistent failure lock.')
