# Work Prompt Recommender

A local skill-style prompt recommender for workplace roles.

## Features

- Automatic role detection across 7 roles: any role, sales, customer success, product, engineers, hr, it
- Automatic language detection from user input
- Bilingual output (English + Chinese)
- Top 3 prompt recommendations
- Modular logic with unified project structure

## Quick Start

```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
python scripts/demo.py
python scripts/recommend.py --input "Need a customer renewal risk summary"
```

## CLI

```bash
python scripts/recommend.py --input "你的需求描述"
python scripts/recommend.py --input "Build a feature PRD" --top-k 3 --format text
python scripts/recommend.py --input "Analyze IT incident root cause" --format json
```

## Output Structure

Each recommended item includes:

- Prompt (EN)
- 提示词(中文)
- How to use / 使用说明
- Example input / 示例输入

## Testing

```bash
pytest
```

## License

MIT
