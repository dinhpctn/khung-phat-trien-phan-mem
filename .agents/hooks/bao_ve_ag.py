#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cầu nối hook PreToolUse của Antigravity sang .claude/hooks/bao_ve.py: một bộ quy tắc cho cả hai.
Antigravity bỏ qua hook bị lỗi (cho qua), nên ở đây mọi lỗi đều phải trả về deny và thoát mã 0."""
import json, os, subprocess, sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[2]
DOC = {"read_file", "view_file"}
GHI = {"write_file", "write_to_file"}
SUA = {"edit_file", "replace_file_content", "multi_replace_file_content"}


def tra(qd, ly_do=""):
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({"decision": qd, "reason": ly_do} if ly_do else {"decision": qd}, ensure_ascii=False))
    sys.exit(0)


def doi(d):
    g = d["toolCall"]
    ten, a = g["name"], g.get("args") or {}
    tep = next((a[k] for k in ("Path", "AbsolutePath", "TargetFile") if a.get(k)), "")
    chung = {"session_id": d.get("rootConversationId") or d.get("conversationId", ""), "permission_mode": ""}
    if ten == "run_command":
        lenh = a.get("CommandLine")
        if not lenh:
            raise ValueError("không đọc được nội dung lệnh")
        return {**chung, "tool_name": "PowerShell", "tool_input": {"command": lenh}}
    if ten in DOC | GHI | SUA:
        if not tep:
            raise ValueError("không đọc được đường dẫn tệp")
        if ten in DOC:
            return {**chung, "tool_name": "Read", "tool_input": {"file_path": tep}}
        nd = a.get("Content") or a.get("CodeContent") or a.get("Replacement") or a.get("ReplacementContent") or json.dumps(a.get("ReplacementChunks", ""), ensure_ascii=False)
        return {**chung, "tool_name": "Write" if ten in GHI else "Edit", "tool_input": {"file_path": tep, "content": nd}}
    return None


def main():
    d = doi(json.loads(sys.stdin.buffer.read().decode("utf-8")))
    if d is None:
        tra("allow")
    r = subprocess.run([sys.executable, str(GOC / ".claude/hooks/bao_ve.py")], input=json.dumps(d).encode(), capture_output=True, timeout=20,
                       env={**os.environ, "CLAUDE_PROJECT_DIR": str(GOC), "KHUNG_PHAN_MEM": "Antigravity"})
    if r.returncode:
        tra("deny", "Hook bảo vệ lỗi: " + r.stderr.decode("utf-8", "replace").strip()[:300])
    ra = r.stdout.decode("utf-8").strip()
    if not ra:
        tra("allow")
    k = json.loads(ra)["hookSpecificOutput"]
    tra({"deny": "deny", "ask": "force_ask"}[k["permissionDecision"]], k["permissionDecisionReason"])


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except BaseException as e:
        tra("deny", f"Hook bảo vệ lỗi, chặn để an toàn: {e}")
