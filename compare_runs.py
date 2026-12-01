"""Diff two acceptance reports by endpoint and expectation."""
import csv
import json
import sys
from pathlib import Path


def read(path):
    with Path(path).open(encoding="utf-8-sig",newline="") as f:
        results={}
        for row in csv.DictReader(f):
            key=row["path"]
            if key in results or row["passed"] not in {"True","False"}:
                raise ValueError("Duplicate endpoint or invalid verdict: "+key)
            expected=(row["expected_status"],row["field"],row["expected_value"])
            results[key]=(expected,row["passed"]=="True")
        return results


def diff(before,after):
    changes={}
    for key in sorted(before.keys()|after.keys()):
        if key not in after: verdict="用例缺失"
        elif key not in before: verdict="新增通过" if after[key][1] else "新增失败"
        elif before[key][0]!=after[key][0]: verdict="验收条件变更"
        elif before[key][1] and not after[key][1]: verdict="回退"
        elif not before[key][1] and after[key][1]: verdict="恢复"
        else: verdict="持续通过" if after[key][1] else "持续失败"
        changes[key]=verdict
    return changes


if __name__=="__main__":
    print(json.dumps(diff(read(sys.argv[1]),read(sys.argv[2])),ensure_ascii=False,indent=2))
