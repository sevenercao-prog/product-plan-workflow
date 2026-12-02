#!/usr/bin/env python3
"""PRD 结构校验（3.0）。

用法：
  python3 check_prd.py <PRD.md> [--mode 0-1|存量] [--json]

检查对象：按 write-prd/references/prd-template.md 组织的 Markdown PRD
（飞书文档先导出为 Markdown 再检查；不绑定特定应用或账号）。

只检查结构，不检查业务内容。退出码：0 全部通过；1 有 ERROR；2 输入问题。
"""
import re
import sys
import json
import argparse

ALLOWED_H3 = {"基础规则", "查询条件", "查询列表", "查询列表或字段", "字段", "表单字段",
              "操作", "操作按钮", "操作记录", "Tab", "页签"}
H1_TAG = re.compile(r"^#\s+【(新增|调整)】\S")
H2 = re.compile(r"^##\s+(.+)$")
H3 = re.compile(r"^###\s+(.+)$")
H1 = re.compile(r"^#\s+(.+)$")
MANUAL_NUM = re.compile(r"^\s*(\d+(\.\d+)+|[一二三四五六七八九十]+、|\(\d+\)|（\d+）)\s*\S")
VERSION_TABLE = re.compile(r"^\|?\s*(版本|版本号|修订|变更记录|修改人|日期)\s*\|")
RXXX = re.compile(r"\bR-\d{2,}\b")
STRIKE = re.compile(r"~~[^~]+~~")
BUTTON_LINE = re.compile(r"^\s*(\d+\.|-|\*)\s*【?([^：:】]{1,20})】?[：:]")
PERM = "按钮需操作权限"
ENTRY = re.compile(r"(页面入口|入口)[：:]")
ERROR_TEXT = re.compile(r"(报错|提示)[“\"「]")
STATE_CHANGE = re.compile(r"(状态|生效状态|主状态)[^\n]{0,20}(→|->|变为|改为|置为)")
SYS_INTERACT = re.compile(r"^##\s+系统交互")
STATE_TABLE = re.compile(r"^\|?\s*状态\s*\|\s*(触发条件|触发)\s*\|")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--mode", choices=["0-1", "存量"], default=None,
                    help="0-1 要求所有 H1 为【新增】；存量允许【新增】/【调整】；不填则只检查带标签")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--skip-first-h1", action="store_true", help="范例/说明文件：第一个 H1 是文件标题，不按需求检查")
    a = ap.parse_args()
    try:
        lines = open(a.path, encoding="utf-8").read().split("\n")
    except Exception as e:
        print(f"ERROR 读取失败: {e}", file=sys.stderr); sys.exit(2)

    errors, warns = [], []
    def err(ln, code, msg): errors.append({"line": ln, "code": code, "msg": msg})
    def warn(ln, code, msg): warns.append({"line": ln, "code": code, "msg": msg})

    # ---------- 文档级 ----------
    h1s = [(i + 1, l) for i, l in enumerate(lines) if H1.match(l)]
    if a.skip_first_h1 and h1s:
        h1s = h1s[1:]
    if not h1s:
        err(0, "NO_H1", "没有需求 H1")
    for ln, l in h1s:
        m = H1_TAG.match(l)
        if not m:
            err(ln, "H1_TAG", f"需求 H1 必须以【新增】或【调整】开头：{l.strip()[:40]}")
        elif a.mode == "0-1" and m.group(1) != "新增":
            err(ln, "H1_TAG_01", f"0-1 项目所有需求必须标【新增】：{l.strip()[:40]}")
        # 页面入口在 H1 下第一行非空内容
        j = ln
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j >= len(lines) or not ENTRY.search(lines[j]):
            err(ln, "H1_ENTRY", "H1 下第一行必须是「页面入口：…」")

    for i, l in enumerate(lines, 1):
        if VERSION_TABLE.match(l):
            err(i, "VERSION_TABLE", "PRD 不要版本表")
        if MANUAL_NUM.match(l) and not l.lstrip().startswith("#"):
            err(i, "MANUAL_NUM", f"手写多级编号，改用列表层级：{l.strip()[:40]}")
        if RXXX.search(l):
            err(i, "RXXX", "正文不得出现 R-XXX 规则编号")
        if STRIKE.search(l):
            err(i, "STRIKE", "PRD 不用删除线；删除内容不写")
        if STATE_TABLE.match(l):
            err(i, "STATE_TABLE", "状态机说明表属于系统框架画板，PRD 不重复")
        if re.match(r"^#{1,3}\s+(功能点设计|公共设计|权限设计|测试|验收|回归)", l):
            err(i, "FORBIDDEN_SECTION", f"不允许的章节：{l.strip()}")

    # ---------- 页面 H2 / 分组 H3 ----------
    cur_h1 = cur_h2 = None
    in_sys = False
    h2_count_per_h1 = {}
    first_h1_seen = False
    for i, l in enumerate(lines, 1):
        if H1.match(l):
            if a.skip_first_h1 and not first_h1_seen:
                first_h1_seen = True; continue
            cur_h1, cur_h2 = i, None; in_sys = False; h2_count_per_h1[cur_h1] = 0
        elif H2.match(l):
            cur_h2 = i; in_sys = bool(SYS_INTERACT.match(l))
            if cur_h1 is None:
                if not a.skip_first_h1:
                    err(i, "H2_NO_H1", "页面 H2 出现在任何需求 H1 之前")
            else:
                h2_count_per_h1[cur_h1] += 1
        elif H3.match(l):
            name = H3.match(l).group(1).strip()
            if cur_h2 is None:
                err(i, "H3_NO_H2", f"分组 H3 没有所属页面 H2：{name}")
            if not in_sys and name not in ALLOWED_H3 and not name.startswith(("操作", "Tab", "字段")):
                warn(i, "H3_NAME", f"H3 名称不在常用分组内（基础规则/查询条件/查询列表或字段/操作/操作记录）：{name}")
    for h1, n in h2_count_per_h1.items():
        if n == 0:
            err(h1, "H1_NO_H2", "需求 H1 下没有页面 H2")

    # ---------- 按钮 ----------
    # 粗略：在「操作」H3 下，形如「1. 按钮名：」的行视为按钮；向下取到下一个同级按钮或标题为该按钮块
    in_ops = False
    btn_blocks = []
    cur = None
    for i, l in enumerate(lines, 1):
        if H3.match(l):
            in_ops = H3.match(l).group(1).strip().startswith("操作") and "记录" not in l
            if cur: btn_blocks.append(cur); cur = None
            continue
        if H1.match(l) or H2.match(l):
            if cur: btn_blocks.append(cur); cur = None
            in_ops = False; continue
        if not in_ops: continue
        m = BUTTON_LINE.match(l)
        if m and re.match(r"^ {0,1}\d+\.", l):
            if cur: btn_blocks.append(cur)
            cur = {"line": i, "name": m.group(2), "text": l}
        elif cur:
            cur["text"] += "\n" + l
    if cur: btn_blocks.append(cur)

    for b in btn_blocks:
        t = b["text"]; n = b["name"]
        if re.fullmatch(r"(取消|关闭|返回)", n):
            continue
        if PERM not in t:
            err(b["line"], "BTN_PERM", f"按钮「{n}」缺固定写法「{PERM}」")
        is_mutating = not re.search(r"查询|重置|导出|查看|详情|返回|取消$", n)
        if is_mutating:
            if not ERROR_TEXT.search(t) and "校验" in t:
                warn(b["line"], "BTN_ERRTEXT", f"按钮「{n}」有校验但没有带引号的报错文案")
            if not STATE_CHANGE.search(t) and re.search(r"提交|通过|驳回|审核|发起|启用|停用|确认", n):
                warn(b["line"], "BTN_STATE", f"按钮「{n}」看起来改变状态，但没写「A → B」状态变更")
        if "沿用现有授权" in t:
            warn(b["line"], "BTN_REDUNDANT_PERM", f"按钮「{n}」不必重复「沿用现有授权」")

    # ---------- 操作记录 / 系统交互 ----------
    for i, l in enumerate(lines, 1):
        if re.search(r"操作人[：:]\s*[^{\s]{2,}", l) and "{{" not in l and "操作记录" in "".join(lines[max(0, i - 15):i]):
            warn(i, "OPLOG_VAR", "操作记录变量应用 {{ }} 包裹")
    if any(re.search(r"接口|回调|通知[本对]方系统|消息提醒", l) for l in lines) and not any(SYS_INTERACT.match(l) for l in lines):
        warn(0, "SYS_INTERACT", "正文提到接口/回调/消息提醒，但没有可选 H2「系统交互」")

    # ---------- 输出 ----------
    result = {"file": a.path, "errors": errors, "warnings": warns,
              "summary": {"h1": len(h1s), "buttons": len(btn_blocks), "errors": len(errors), "warnings": len(warns)}}
    if a.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        for e in errors: print(f"ERROR  L{e['line']:<4} {e['code']:<18} {e['msg']}")
        for w in warns:  print(f"WARN   L{w['line']:<4} {w['code']:<18} {w['msg']}")
        s = result["summary"]
        print(f"\n{a.path}: H1 {s['h1']} | 按钮 {s['buttons']} | ERROR {s['errors']} | WARN {s['warnings']}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
