# GPT Review Note

Please review this compact R35-R39 package, not the full `xiaobei-core` repository.

```text
R35=PASS_R35_COMPACT_TEACHER_EXPERIENCE_REVIEW_PACKAGE
R36=PASS_R36_RUNTIME_GATE_AUDIT_ONLY
R37=PASS_R37_READONLY_ENDPOINT_BRIDGE_CONTRACT
R38=PASS_R38_MODEL_SANDBOX_CONTRACT_MOCK_SINGLE_CASE
R39=PASS_R39_CANDIDATE_PREVIEW_BACKFILL
provider_model_call=NO
real_write=NO
formal_apply=NO
NEXT_STAGE=R40_FORMAL_APPLY_DECISION_REQUIRES_USER_REVIEW
```

Please check:

1. R35 separates review mode and product mode, and product mode still remains teacher-understandable.
2. The five teacher scenarios are complete, especially `这段教案太乱` as `problem_target=4级内容组织问题` with `diagnosis_entry=顶部小教状态/判断区`.
3. R36 only audits gates and does not connect runtime.
4. R37 is readonly bridge contract only.
5. R38 is mock-only and makes no real provider/model call.
6. R39 backfills the mock candidate into preview only, without overwriting or applying.
7. R40 must require user review before formal apply.
