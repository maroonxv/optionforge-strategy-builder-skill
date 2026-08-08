#!/usr/bin/env python3
"""校验 quant-strategy-builder 的双端 skill-only plugin 组合。"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
CANONICAL_SKILLS = [
    "quant-strategy-builder",
    "design-trend-momentum-strategy",
    "design-mean-reversion-strategy",
    "design-factor-rotation-strategy",
    "design-relative-value-strategy",
    "design-volatility-options-strategy",
    "implement-cn-equity-etf-strategy",
    "implement-cn-futures-strategy",
    "implement-listed-options-strategy",
    "verify-quant-strategy",
]
ADAPTERS = [
    "vnpy",
    "rqalpha",
    "tqsdk",
    "qteasy",
    "optionforge",
    "lean",
    "freqtrade",
    "backtrader",
]
REQUIRED_FILES = [
    ".codex-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    "references/strategy-spec.md",
    "references/framework-routing.md",
    "skills/verify-quant-strategy/references/validation-matrix.md",
    *[f"references/adapters/{adapter}.md" for adapter in ADAPTERS],
]
LINK_RE = re.compile(r"\]\(([^)]+)\)")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if match is None:
        raise ValueError(f"{path}: 缺少有效 YAML frontmatter")
    fields: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if ":" not in raw_line or raw_line.startswith((" ", "\t")):
            raise ValueError(f"{path}: frontmatter 行格式无效：{raw_line}")
        key, value = raw_line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"\'')
    return fields


def load_json(path: Path, errors: list[str]) -> dict | list | None:
    if not path.is_file():
        errors.append(f"缺少文件：{path.relative_to(REPO_ROOT)}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(f"JSON 无法读取：{path.relative_to(REPO_ROOT)}（{exc}）")
        return None


def validate_links(path: Path, errors: list[str]) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"UTF-8 无法读取：{path.relative_to(REPO_ROOT)}（{exc}）")
        return
    if "�" in text:
        errors.append(f"文件含 Unicode 替换字符：{path.relative_to(REPO_ROOT)}")
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "<")):
            continue
        target = target.rstrip(">")
        candidate = (path.parent / target).resolve()
        if not candidate.is_file():
            errors.append(
                f"Markdown 链接不存在：{path.relative_to(REPO_ROOT)} -> {raw_target}"
            )


def validate_yaml_interface(path: Path, skill_name: str, errors: list[str]) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"无法读取 {path.relative_to(REPO_ROOT)}：{exc}")
        return
    for key in ("display_name", "short_description", "default_prompt"):
        match = re.search(rf"^\s\s{re.escape(key)}:\s*[\"']?(.*?)[\"']?\s*$", text, re.MULTILINE)
        if match is None or not match.group(1).strip():
            errors.append(f"{skill_name}: openai.yaml 缺少 interface.{key}")
    short = re.search(r'^\s{2}short_description:\s*["\']?(.*?)["\']?\s*$', text, re.MULTILINE)
    if short and not 25 <= len(short.group(1).strip()) <= 64:
        errors.append(f"{skill_name}: interface.short_description 必须为 25-64 个字符")
    prompt = re.search(r'^\s{2}default_prompt:\s*["\']?(.*?)["\']?\s*$', text, re.MULTILINE)
    if prompt and f"${skill_name}" not in prompt.group(1):
        errors.append(f"{skill_name}: default_prompt 必须显式提及 ${skill_name}")
    policy = re.search(r"(?ms)^policy:\s*\n(.*?)(?:\n[^ ]|\Z)", text)
    if policy and re.search(r"allow_implicit_invocation:\s*true", policy.group(1), re.IGNORECASE):
        errors.append(f"{skill_name}: policy.allow_implicit_invocation 必须为 false")
    if not policy or not re.search(r"allow_implicit_invocation:\s*false", policy.group(1), re.IGNORECASE):
        errors.append(f"{skill_name}: 缺少 policy.allow_implicit_invocation: false")


def validate_plugin_manifests(errors: list[str]) -> None:
    codex = load_json(REPO_ROOT / ".codex-plugin/plugin.json", errors)
    claude = load_json(REPO_ROOT / ".claude-plugin/plugin.json", errors)
    marketplace = load_json(REPO_ROOT / ".claude-plugin/marketplace.json", errors)
    repo_marketplace = load_json(REPO_ROOT / ".agents/plugins/marketplace.json", errors)
    if isinstance(codex, dict):
        if codex.get("name") != "quant-strategy-builder":
            errors.append("Codex plugin name 必须为 quant-strategy-builder")
        if codex.get("skills") != "./skills/":
            errors.append("Codex plugin skills 必须指向 ./skills/")
        if not isinstance(codex.get("interface", {}).get("defaultPrompt"), list):
            errors.append("Codex plugin interface.defaultPrompt 必须是数组")
    if isinstance(claude, dict) and claude.get("name") != "quant-strategy-builder":
        errors.append("Claude plugin name 必须为 quant-strategy-builder")
    if isinstance(marketplace, dict):
        plugins = marketplace.get("plugins")
        if not isinstance(plugins, list) or not plugins:
            errors.append("Claude marketplace 必须至少包含一个 plugin")
        else:
            entry = plugins[0]
            if entry.get("name") != "quant-strategy-builder":
                errors.append("Claude marketplace plugin name 不匹配")
            if len(entry.get("skills", [])) != len(CANONICAL_SKILLS):
                errors.append("Claude marketplace 必须列出全部包装 skills")
    if isinstance(repo_marketplace, dict):
        plugins = repo_marketplace.get("plugins")
        if not isinstance(plugins, list) or not plugins or plugins[0].get("name") != "quant-strategy-builder":
            errors.append("Codex repo marketplace 缺少 quant-strategy-builder")
        elif plugins[0].get("source", {}).get("path") != "./":
            errors.append("Codex repo marketplace source.path 必须为 ./")


def validate_skills(errors: list[str]) -> None:
    canonical_root = REPO_ROOT / "skills"
    wrapper_root = REPO_ROOT / "claude-skills"
    for name in CANONICAL_SKILLS:
        skill_root = canonical_root / name
        skill_md = skill_root / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"缺少 canonical skill：skills/{name}/SKILL.md")
            continue
        try:
            frontmatter = parse_frontmatter(skill_md)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if frontmatter.get("name") != name:
            errors.append(f"skills/{name}: frontmatter name 不匹配")
        if not frontmatter.get("description"):
            errors.append(f"skills/{name}: description 不能为空")
        agent_yaml = skill_root / "agents/openai.yaml"
        if not agent_yaml.is_file():
            errors.append(f"缺少 Codex metadata：skills/{name}/agents/openai.yaml")
        else:
            validate_yaml_interface(agent_yaml, name, errors)
        wrapper = wrapper_root / name / "SKILL.md"
        if not wrapper.is_file():
            errors.append(f"缺少 Claude wrapper：claude-skills/{name}/SKILL.md")
        else:
            try:
                wrapper_frontmatter = parse_frontmatter(wrapper)
            except ValueError as exc:
                errors.append(str(exc))
            else:
                if wrapper_frontmatter.get("name") != name:
                    errors.append(f"claude-skills/{name}: frontmatter name 不匹配")
                if wrapper_frontmatter.get("disable-model-invocation") != "true":
                    errors.append(f"claude-skills/{name}: 必须设置 disable-model-invocation: true")
        validate_links(skill_md, errors)
        validate_links(agent_yaml, errors)
        validate_links(wrapper, errors)


def validate_shared_files(errors: list[str]) -> None:
    for raw in REQUIRED_FILES:
        path = REPO_ROOT / raw
        if not path.is_file():
            errors.append(f"缺少共享文件：{raw}")
        elif path.suffix.lower() in {".md", ".yaml", ".json"}:
            validate_links(path, errors) if path.suffix.lower() == ".md" else None


def main() -> int:
    errors: list[str] = []
    validate_plugin_manifests(errors)
    validate_skills(errors)
    validate_shared_files(errors)
    if errors:
        print("Skill 组合校验失败：")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Skill 组合校验通过：{REPO_ROOT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
