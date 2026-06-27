from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_ROOT = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1"
R35_DIR = OUT_ROOT / "1013R_R35_compact_teacher_experience_review_package"
R36_DIR = OUT_ROOT / "1013R_R36_runtime_gate_audit_only"
R37_DIR = OUT_ROOT / "1013R_R37_readonly_endpoint_bridge_contract"
R38_DIR = OUT_ROOT / "1013R_R38_model_sandbox_contract_mock_single_case"
R39_DIR = OUT_ROOT / "1013R_R39_candidate_preview_backfill"


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def report_header(stage: str, status: str) -> str:
    return f"""# {stage}

```text
stage_id={stage}
status={status}
generated_at={now()}
runtime_connected=false
provider_called=false
model_called=false
database_written=false
feishu_written=false
memory_written=false
formal_apply_performed=false
save_performed=false
export_performed=false
archive_performed=false
```
"""


def build_teacher_walkthrough(scenarios: list[dict[str, Any]]) -> str:
    lines = [
        "# 1013R_R35 Teacher Walkthrough",
        "",
        "R35 把 R34 的红色删除层和产品态分开：review mode 保留红色层给 GPT/Codex 审核，product mode 默认隐藏这些层，只保留老师能理解的轻提示、工具分组、小教判断区和动作门说明。",
        "",
        "五个固定场景：",
    ]
    for item in scenarios:
        lines.append("")
        lines.append(f"## {item['user_input']}")
        for key in [
            "xiaojiao_judgement",
            "problem_target",
            "diagnosis_entry",
            "tool_id",
            "slot_id",
            "visible_result",
            "teacher_explanation",
            "expected_ui_state",
        ]:
            lines.append(f"- {key}: {item.get(key)}")
        lines.append(f"- blocked: {item.get('blocked')}")
        lines.append(f"- action_gate_required: {item.get('action_gate_required')}")
    lines.extend(
        [
            "",
            "边界：preview_only=true；formal_apply_allowed=false；不接 runtime/provider/model；不写数据库/飞书/记忆；不真实保存/导出/归档。",
        ]
    )
    return "\n".join(lines) + "\n"


def build_r36_report(r36: dict[str, Any]) -> str:
    lines = [report_header(r36["stage"], r36["final_status"]), "", "## Audit Matrix", ""]
    for row in r36["audit_matrix"]:
        lines.append(f"- {row['capability']}: {row['decision']} - {row['reason']}")
    return "\n".join(lines) + "\n"


def build_r37_contract_md(r37: dict[str, Any]) -> str:
    contract = r37["bridge_contract"]
    return (
        report_header(r37["stage"], r37["final_status"])
        + f"""
## Contract

- input: {contract['input']}
- output: {contract['output']}
- allowed_sources: {', '.join(contract['allowed_sources'])}
- write_allowed: false
- formal_apply_allowed: false

Blocked objects: save_lesson, export_courseware, export_worksheet, write_feishu, write_memory, formal_apply.
"""
    )


def build_r38_contract_md(r38: dict[str, Any]) -> str:
    return (
        report_header(r38["stage"], r38["final_status"])
        + """
## Model Sandbox

This stage defines a mock-only model sandbox contract. It does not call any provider, does not use any API key, and does not overwrite lesson content. The single candidate is a fixture for preview validation only.

If a real provider/model call becomes necessary, the stage must stop with BLOCKED and request user authorization.
"""
    )


def build_r39_contract_md(r39: dict[str, Any]) -> str:
    return (
        report_header(r39["stage"], r39["final_status"])
        + """
## Candidate Preview Backfill

The R38 mock candidate is shown in product-mode candidate preview with 修改前 / 修改后 / 小教建议 / 风险提醒 / 教师确认门. It does not overwrite the original lesson, does not save, does not export, and keeps formal_apply_allowed=false.
"""
    )


def build_gpt_review_note(continuous: dict[str, Any]) -> str:
    statuses = continuous["stage_statuses"]
    return f"""# GPT Review Note

This is the continuous R35-R39 review package for the prep-room experience candidate preview line.

```text
R35={statuses['R35']}
R36={statuses['R36']}
R37={statuses['R37']}
R38={statuses['R38']}
R39={statuses['R39']}
provider_model_call=NO
real_write=NO
formal_apply=NO
NEXT_STAGE=R40_FORMAL_APPLY_DECISION_REQUIRES_USER_REVIEW
```

Please review whether the package may proceed to the R40 decision gate. R40 must be reviewed by the user before any real save, export, archive, database, Feishu, memory, provider/model call, or formal apply is allowed.
"""


def main() -> None:
    from backend.xiaobei_ai import (
        prep_room_continuous_experience_candidate_preview_1013R_R35_R39 as r35_r39,
    )

    r35 = r35_r39.build_r35_package()
    r36 = r35_r39.build_r36_audit_matrix()
    r37 = r35_r39.build_r37_contract()
    r38 = r35_r39.build_r38_mock_single_case()
    r39 = r35_r39.build_r39_candidate_preview()
    continuous = r35_r39.build_continuous_result()

    write_json(R35_DIR / "1013R_R35_result.json", {k: v for k, v in r35.items() if not k.endswith("_html")})
    write_json(R35_DIR / "1013R_R35_teacher_experience_scenarios.json", r35["teacher_experience_scenarios"])
    write_json(R35_DIR / "1013R_R35_product_dom_smoke.json", r35["product_dom_smoke"])
    write_json(R35_DIR / "1013R_R35_review_dom_smoke.json", r35["review_dom_smoke"])
    write_json(R35_DIR / "1013R_R35_screenshot_smoke.json", r35["screenshot_smoke"])
    write_text(R35_DIR / "prep_room_R35_review_mode.html", r35["review_mode_html"])
    write_text(R35_DIR / "prep_room_R35_product_mode.html", r35["product_mode_html"])
    write_text(R35_DIR / "teacher_walkthrough_R35.md", build_teacher_walkthrough(r35["teacher_experience_scenarios"]))
    write_text(R35_DIR / "GPT_REVIEW_NOTE.md", build_gpt_review_note(continuous))
    write_text(R35_DIR / "1013R_R35_report.md", report_header(r35["stage"], r35["final_status"]))

    write_json(R36_DIR / "1013R_R36_runtime_gate_audit_matrix.json", r36["audit_matrix"])
    write_json(R36_DIR / "1013R_R36_result.json", r36)
    write_text(R36_DIR / "1013R_R36_report.md", build_r36_report(r36))

    write_json(R37_DIR / "R37_readonly_bridge_schema.json", r37["schema"])
    write_json(R37_DIR / "R37_fixture_viewmodel.json", r37["fixture_viewmodel"])
    write_json(R37_DIR / "R37_result.json", r37)
    write_text(R37_DIR / "R37_readonly_bridge_contract.md", build_r37_contract_md(r37))

    write_json(R38_DIR / "R38_prompt_input_schema.json", r38["prompt_input_schema"])
    write_json(R38_DIR / "R38_model_output_schema.json", r38["model_output_schema"])
    write_json(R38_DIR / "R38_candidate_patch_schema.json", r38["candidate_patch_schema"])
    write_json(R38_DIR / "R38_mock_candidate_fixture.json", r38["mock_candidate_fixture"])
    write_json(R38_DIR / "R38_result.json", r38)
    write_text(R38_DIR / "R38_model_sandbox_contract.md", build_r38_contract_md(r38))

    write_json(R39_DIR / "R39_candidate_preview_state.json", r39["candidate_preview_state"])
    write_json(R39_DIR / "R39_result.json", {k: v for k, v in r39.items() if not k.endswith("_html")})
    write_text(R39_DIR / "R39_product_mode_candidate_preview.html", r39["product_mode_candidate_preview_html"])
    write_text(R39_DIR / "R39_candidate_preview_backfill_contract.md", build_r39_contract_md(r39))

    if not continuous["ok"]:
        raise SystemExit("BLOCKED: one or more R35-R39 stages failed")
    print("PASS: 1013R R35-R39 continuous package artifacts built")


if __name__ == "__main__":
    main()
