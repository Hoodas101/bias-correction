#!/usr/bin/env python3
"""
CI Linter, Output Invariant Enforcer & Single-Source AGENTS.md Generator
Part of the `bias-correction` skill (scripts/enforce_bias_lints.py).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import List

MAX_SKILL_BYTES = 450
MAX_CATALOG_DESC_BYTES = 160

HARDCODED_PATH_RE = re.compile(r"/Users/[^/\s]+/|C:\\Users\\[^\\\s]+\\")
INTERNAL_ID_RE = re.compile(r"\b(?:BC|TM)#\d+\b")

KNOWN_BIAS_LABELS = (
    "沉没成本",
    "确认偏误",
    "幸存者偏差",
    "从众效应",
    "权威偏误",
    "过度自信",
    "动机性推理",
    "基础概率忽视",
    "锚定效应",
    "损失厌恶",
    "框架效应",
    "自我服务偏差",
    "滑坡谬误",
    "因果倒置",
    "道德许可",
    "可得性启发",
    "事后诸葛亮",
)

FALSIFICATION_MARKERS = ("验证", "证伪", "反证", "检验", "失败信号", "前提", "如果")


def render_agents_md_from_skill(skill_text: str) -> str:
    """Generate cross-platform AGENTS.md directly from SKILL.md (single source of truth)."""
    fm_match = re.match(r"^---\n(.*?)\n---\n(.*)$", skill_text, flags=re.DOTALL)
    if not fm_match:
        raise ValueError("Invalid SKILL.md: missing YAML frontmatter")
    fm_body, md_body = fm_match.group(1), fm_match.group(2).strip()
    desc_match = re.search(r"^description:\s*(.+)$", fm_body, flags=re.MULTILINE)
    desc = desc_match.group(1).strip() if desc_match else ""
    return (
        "<!-- AUTO-GENERATED FROM SKILL.md BY scripts/enforce_bias_lints.py. DO NOT EDIT DIRECTLY. -->\n"
        "# Bias Correction Agent Rules\n\n"
        f"> 触发范围：{desc}\n\n"
        f"{md_body}\n"
    )


def lint_skill_file(skill_path: Path) -> List[str]:
    errors: List[str] = []
    raw = skill_path.read_bytes()
    if len(raw) > MAX_SKILL_BYTES:
        errors.append(f"[SIZE] {skill_path}: {len(raw)}B exceeds budget {MAX_SKILL_BYTES}B")

    text = raw.decode("utf-8")
    if HARDCODED_PATH_RE.search(text):
        errors.append(f"[HARDCODED_PATH] {skill_path}: contains machine-specific user path")
    if INTERNAL_ID_RE.search(text):
        errors.append(f"[INTERNAL_ID] {skill_path}: contains deprecated cross-repo ID (BC#/TM#)")

    fm_match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.DOTALL)
    if not fm_match:
        return errors + [f"[SCHEMA] {skill_path}: missing or malformed YAML frontmatter"]

    desc_match = re.search(r"^description:\s*(.+)$", fm_match.group(1), flags=re.MULTILINE)
    if not desc_match:
        errors.append(f"[SCHEMA] {skill_path}: missing frontmatter 'description'")
    else:
        desc_b = len(desc_match.group(1).strip().encode("utf-8"))
        if desc_b > MAX_CATALOG_DESC_BYTES:
            errors.append(f"[CATALOG_BLOAT] {skill_path}: description is {desc_b}B (> {MAX_CATALOG_DESC_BYTES}B)")

    return errors


def lint_bias_response(output_text: str, mode: str = "full_audit") -> List[str]:
    """Enforce zero-intrusion bypass, gentle tone, max 2 bias labels, falsification, and depth-1 meta-audit."""
    if mode not in {"bypass", "full_audit", "premise_gate_1para"}:
        raise ValueError(f"Invalid mode '{mode}'")

    errors: List[str] = []
    if INTERNAL_ID_RE.search(output_text):
        errors.append("[INTERNAL_ID_LEAK] Output exposed internal ID (BC#/TM#)")

    if mode == "bypass":
        for word in ("误区", "偏差", "偏误", "沉没成本", "确认偏误"):
            if word in output_text:
                errors.append(f"[ZERO_INTRUSION_VIOLATION] Bypass output included bias marker '{word}'")
        return errors

    if "你错了" in output_text:
        errors.append("[TONE_VIOLATION] Output used confrontational phrase '你错了'")
    if "有没有可能" not in output_text:
        errors.append("[TONE_MISSING] Output missing gentle opener '有没有可能'")

    matched_biases = [b for b in KNOWN_BIAS_LABELS if b in output_text]
    if len(matched_biases) > 2:
        errors.append(f"[OVER_LABELING] Output piled on {len(matched_biases)} bias labels (> 2): {matched_biases}")

    if not any(m in output_text for m in FALSIFICATION_MARKERS):
        errors.append("[MISSING_FALSIFICATION] Output lacks actionable verification or falsification signal")

    if mode == "premise_gate_1para" and ("元层自检" in output_text or "反方自检" in output_text):
        errors.append("[GATE_OVERFLOW] Premise gate emitted standalone meta-audit block")

    meta_hits = len(re.findall(r"(?:反方自检|元层自检|二次纠偏)", output_text))
    if meta_hits > 1:
        errors.append(f"[META_AUDIT_RECURSION] Meta-audit appeared {meta_hits} times (max 1)")

    return errors


def run_self_tests() -> None:
    assert lint_bias_response("Python 最新版本是 3.12。", mode="bypass") == []
    assert any("[ZERO_INTRUSION_VIOLATION]" in e for e in lint_bias_response("Python 3.12。注意一个常见误区。", mode="bypass"))

    good = (
        "有没有可能把已投入的20万剥离，只问今天第一次看到当前数据还会不会投？\n"
        "核心漏洞是沉没成本带来的续投惯性。可执行验证：列出未来30天的留存指标，低于阈值即止损。\n"
        "反方自检：若核心复购数据近两周已连续环比回升，则继续投入的前提成立。"
    )
    assert lint_bias_response(good, mode="full_audit") == []

    noisy = "有没有可能你犯了沉没成本(BC#29)、确认偏误(BC#1)和动机性推理？建议验证。"
    errs = lint_bias_response(noisy, mode="full_audit")
    assert any("[INTERNAL_ID_LEAK]" in e for e in errs)
    assert any("[OVER_LABELING]" in e for e in errs)

    harsh = "结论：立即停止追加投入。这是沉没成本，建议今日重判验证。"
    assert any("[TONE_MISSING]" in e for e in lint_bias_response(harsh, mode="full_audit"))

    recursive = "有没有可能错了？验证信号如下。反方自检：A。二次纠偏：B。"
    assert any("[META_AUDIT_RECURSION]" in e for e in lint_bias_response(recursive, mode="full_audit"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Bias-correction static/runtime linter & AGENTS.md builder")
    parser.add_argument("--skill", type=Path, help="Lint SKILL.md")
    parser.add_argument("--build-agents-md", nargs=2, metavar=("SKILL_MD", "AGENTS_MD"), help="Generate AGENTS.md from SKILL.md")
    parser.add_argument("--check-agents-sync", nargs=2, metavar=("SKILL_MD", "AGENTS_MD"), help="Verify AGENTS.md matches SKILL.md")
    parser.add_argument("--check-response", type=Path, help="JSON file with {output, mode}")
    parser.add_argument("--self-test", action="store_true", help="Run built-in bias lint tests")
    args = parser.parse_args()

    if args.self_test:
        run_self_tests()
        print("SELF-TEST PASSED: All bias-correction static & runtime invariants verified.")
        return 0

    if args.build_agents_md:
        src, dst = Path(args.build_agents_md[0]), Path(args.build_agents_md[1])
        dst.write_text(render_agents_md_from_skill(src.read_text(encoding="utf-8")), encoding="utf-8")
        print(f"GENERATED: {dst} from {src}")
        return 0

    errs: List[str] = []
    if args.skill:
        errs.extend(lint_skill_file(args.skill))
    if args.check_agents_sync:
        src, dst = Path(args.check_agents_sync[0]), Path(args.check_agents_sync[1])
        expected = render_agents_md_from_skill(src.read_text(encoding="utf-8"))
        actual = dst.read_text(encoding="utf-8") if dst.exists() else ""
        if actual != expected:
            errs.append(f"[AGENTS_DRIFT] {dst} is out of sync with {src}; run --build-agents-md")
    if args.check_response:
        payload = json.loads(args.check_response.read_text(encoding="utf-8"))
        errs.extend(lint_bias_response(payload["output"], payload.get("mode", "full_audit")))

    if errs:
        for e in errs:
            print(e, file=sys.stderr)
        return 1
    print("OK: All bias-correction lints passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
