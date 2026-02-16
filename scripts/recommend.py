#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

import yaml


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def detect_language(text: str) -> str:
    zh_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    en_chars = len(re.findall(r"[a-zA-Z]", text))
    return "zh" if zh_chars > en_chars else "en"


def detect_role(user_input: str, roles_config: dict):
    text = normalize(user_input)
    best = ("any-role", 0, [])
    for role_item in roles_config["roles"]:
        role = role_item["role"]
        matched = []
        score = 0
        for kw in role_item.get("aliases", []) + role_item.get("keywords_en", []) + role_item.get("keywords_zh", []):
            if normalize(kw) in text:
                matched.append(kw)
                score += 2 if kw in role_item.get("aliases", []) else 1
        if score > best[1]:
            best = (role, score, matched)
    if best[1] == 0:
        return {"role": "any-role", "confidence": 0.0, "matched_keywords": []}
    confidence = min(1.0, best[1] / 6.0)
    return {"role": best[0], "confidence": round(confidence, 2), "matched_keywords": best[2]}


def role_terms(roles_config: dict, role: str):
    for role_item in roles_config["roles"]:
        if role_item["role"] == role:
            return set(map(normalize, role_item.get("keywords_en", []) + role_item.get("keywords_zh", []) + role_item.get("aliases", [])))
    return set()


def retrieve_candidates(prompts_config: dict, role: str):
    prompts = prompts_config["prompts"]
    role_prompts = [p for p in prompts if p["role"] == role]
    fallback_prompts = [p for p in prompts if p["role"] == "any-role"]
    candidates = role_prompts + fallback_prompts
    seen = set()
    unique = []
    for item in candidates:
        if item["id"] not in seen:
            seen.add(item["id"])
            unique.append(item)
    return unique


def score_prompt(user_input: str, prompt: dict, role: str, language: str, role_vocab: set):
    text = normalize(user_input)
    score = 0.0
    if prompt["role"] == role:
        score += 3.0
    elif prompt["role"] == "any-role":
        score += 1.0

    overlap = 0
    for token in role_vocab:
        if token and token in text:
            overlap += 1
    score += min(2.0, overlap * 0.5)

    if language == "zh":
        score += 0.5 if any(re.search(r"[\u4e00-\u9fff]", t) for t in prompt.get("tags", [])) else 0.2
    else:
        score += 0.3

    return round(score, 3)


def rank_prompts(user_input: str, candidates: list, role: str, language: str, roles_config: dict, top_k: int = 3):
    vocab = role_terms(roles_config, role)
    scored = []
    for c in candidates:
        s = score_prompt(user_input, c, role, language, vocab)
        scored.append((s, c))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:top_k]]


def format_text_output(role_result: dict, language: str, ranked: list):
    lines = []
    lines.append(f"Detected role: {role_result['role']} (confidence={role_result['confidence']})")
    lines.append(f"Detected language: {language}")
    lines.append("")
    for idx, item in enumerate(ranked, start=1):
        lines.append(f"[{idx}] {item['title_en']} / {item['title_zh']}")
        lines.append(f"Prompt (EN): {item['prompt_en']}")
        lines.append(f"提示词(中文): {item['prompt_zh']}")
        lines.append(f"How to use: {item['use_en']}")
        lines.append(f"使用说明: {item['use_zh']}")
        lines.append(f"Example input: {item['example_en']}")
        lines.append(f"示例输入: {item['example_zh']}")
        lines.append("")
    return "\n".join(lines).strip()


def recommend(user_input: str, top_k: int = 3):
    root = Path(__file__).resolve().parents[1]
    roles_config = load_yaml(root / "references" / "roles.yaml")
    prompts_config = load_yaml(root / "references" / "prompts.yaml")

    role_result = detect_role(user_input, roles_config)
    language = detect_language(user_input)
    candidates = retrieve_candidates(prompts_config, role_result["role"])
    ranked = rank_prompts(user_input, candidates, role_result["role"], language, roles_config, top_k=top_k)

    return {
        "detected_role": role_result,
        "detected_language": language,
        "recommendations": ranked,
    }


def main():
    parser = argparse.ArgumentParser(description="Recommend bilingual workplace prompts.")
    parser.add_argument("--input", required=True, help="User request text")
    parser.add_argument("--top-k", type=int, default=3, help="Number of recommendations")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format")
    args = parser.parse_args()

    result = recommend(args.input, top_k=args.top_k)
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_text_output(result["detected_role"], result["detected_language"], result["recommendations"]))


if __name__ == "__main__":
    main()
