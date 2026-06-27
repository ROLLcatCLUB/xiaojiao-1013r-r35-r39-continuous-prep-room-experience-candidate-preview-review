# 1013R_R37_READONLY_ENDPOINT_BRIDGE_CONTRACT

```text
stage_id=1013R_R37_READONLY_ENDPOINT_BRIDGE_CONTRACT
status=PASS_R37_READONLY_ENDPOINT_BRIDGE_CONTRACT
generated_at=2026-06-27T13:48:55+00:00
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

## Contract

- input: lesson_id + room_id + readonly feature flags
- output: readonly viewmodel for prep-room preview
- allowed_sources: fixture, readonly_endpoint_placeholder
- write_allowed: false
- formal_apply_allowed: false

Blocked objects: save_lesson, export_courseware, export_worksheet, write_feishu, write_memory, formal_apply.
