#!/usr/bin/env python3
from recommend import recommend, format_text_output


SAMPLES = [
    "Need an outbound email for a fintech prospect",
    "帮我写一个续约风险评估框架",
    "Create PRD for analytics dashboard",
    "线上 API 延迟很高，帮我排查",
    "Draft interview rubric for data engineer",
]


def main():
    for idx, sample in enumerate(SAMPLES, start=1):
        result = recommend(sample, top_k=3)
        print(f"===== Demo {idx} =====")
        print(f"Input: {sample}")
        print(format_text_output(result["detected_role"], result["detected_language"], result["recommendations"]))
        print()


if __name__ == "__main__":
    main()
