from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R38_model_sandbox_contract_mock_single_case"


def main() -> None:
    errors: list[str] = []
    result = json.loads((OUT_DIR / "R38_result.json").read_text(encoding="utf-8"))
    candidate = json.loads((OUT_DIR / "R38_mock_candidate_fixture.json").read_text(encoding="utf-8"))
    prompt_schema = json.loads((OUT_DIR / "R38_prompt_input_schema.json").read_text(encoding="utf-8"))
    output_schema = json.loads((OUT_DIR / "R38_model_output_schema.json").read_text(encoding="utf-8"))
    if result["model_sandbox_contract"].get("provider_call_allowed") is not False:
        errors.append("provider_call_allowed_not_false")
    if result["model_sandbox_contract"].get("model_call_allowed") is not False:
        errors.append("model_call_allowed_not_false")
    if result["model_sandbox_contract"].get("api_key_allowed") is not False:
        errors.append("api_key_allowed_not_false")
    if candidate.get("provider_call") is not False or candidate.get("model_call") is not False:
        errors.append("candidate_not_mock_only")
    if candidate.get("teacher_confirmation_required") is not True:
        errors.append("candidate_teacher_confirmation_missing")
    if candidate.get("formal_apply_allowed") is not False:
        errors.append("candidate_formal_apply_not_false")
    if prompt_schema.get("properties", {}).get("provider_call_allowed", {}).get("const") is not False:
        errors.append("prompt_schema_provider_const_missing")
    if output_schema.get("properties", {}).get("formal_apply_allowed", {}).get("const") is not False:
        errors.append("output_schema_formal_apply_const_missing")
    for flag in ["provider_called", "model_called", "database_written", "formal_apply_performed"]:
        if result["boundary"].get(flag):
            errors.append(f"boundary_broken:{flag}")
    if result.get("final_status") != "PASS_R38_MODEL_SANDBOX_CONTRACT_MOCK_SINGLE_CASE":
        errors.append("final_status_mismatch")
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R38 model sandbox contract mock single case")


if __name__ == "__main__":
    main()
