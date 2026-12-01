from pathlib import Path
from compare_runs import read,diff
base=Path(__file__).parent
before=read(base/"examples/before/acceptance.csv");after=read(base/"examples/after/acceptance.csv")
assert diff(before,after)["/version"]=="恢复"
assert list(diff(before,after).values()).count("持续通过")==3
assert diff(after,before)["/version"]=="回退"
short=dict(after);short.pop("/version")
assert diff(before,short)["/version"]=="用例缺失"
assert diff(short,before)["/version"]=="新增失败"
assert diff(short,after)["/version"]=="新增通过"
assert diff(before,before)["/version"]=="持续失败"
assert diff(before,read(base/"examples/mismatch/acceptance.csv"))["/version"]=="验收条件变更"
print("PASS: eight verdict types; baseline comparison = 1 recovered + 3 stable")
