# 1013R_R36_RUNTIME_GATE_AUDIT_ONLY

```text
stage_id=1013R_R36_RUNTIME_GATE_AUDIT_ONLY
status=PASS_R36_RUNTIME_GATE_AUDIT_ONLY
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


## Audit Matrix

- 大单元读取: allow_readonly - 只读 viewmodel 可用于左侧目录和单元定位。
- 单课 viewmodel 读取: allow_readonly - 只读读取当前课时结构，不改写教案正文。
- 课件 viewmodel 读取: allow_readonly - 可读取课件草稿结构用于预览入口。
- 大屏 viewmodel 读取: allow_readonly - 可读取大屏草稿结构用于预览。
- 资料索引读取: allow_readonly - 可读资料索引，但不能写入资料库。
- 评价维度读取: allow_readonly - 可读已有维度；缺失时 blocked。
- 候选生成: allow_fixture_only - R38 仅 mock candidate，不调用真实模型。
- 候选预览: allow_fixture_only - R39 仅回填候选预览，不覆盖原文。
- 保存备课本: hold - 进入 R40 formal apply 决策前不得执行。
- 导出课件: hold - 需要教师确认和正式导出授权。
- 导出学习单: hold - 需要教师确认和正式导出授权。
- 写数据库: forbidden - 当前连续推进包禁止真实写入。
- 写飞书: forbidden - 当前连续推进包禁止真实外部写入。
- 写记忆: forbidden - 当前连续推进包禁止记忆写入。
- formal apply: forbidden - R40 前必须停止给用户审核。
- 学生数据读取: forbidden - 当前包不接真实学生数据。
