---
name: work-prompt-recommender
description: Recommend top workplace prompts based on user input by detecting role and language, then returning bilingual top-3 prompts with usage instructions and example inputs. Use when users ask for prompt recommendations for roles including any role, sales, customer success, product, engineers, HR, and IT.
---

# Work Prompt Recommender

Follow this workflow:

1. Detect user role from input text with keyword scoring.
2. Detect language (`zh` or `en`) from text composition.
3. Retrieve prompts from the matched role and fallback pool (`any-role`).
4. Rank prompts with role relevance, keyword overlap, and language affinity.
5. Format top 3 output in bilingual form:
   - Prompt (EN)
   - 提示词(中文)
   - How to use / 使用说明
   - Example input / 示例输入

Use resources:

- `references/roles.yaml` for role definitions and keyword dictionaries.
- `references/prompts.yaml` for prompt content.
- `scripts/recommend.py` for deterministic recommendation pipeline.
- `scripts/demo.py` for interactive examples.
