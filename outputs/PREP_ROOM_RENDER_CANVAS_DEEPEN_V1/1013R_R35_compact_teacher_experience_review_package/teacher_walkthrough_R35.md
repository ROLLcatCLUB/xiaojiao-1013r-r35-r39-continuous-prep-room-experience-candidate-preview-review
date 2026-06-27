# 1013R_R35 Teacher Walkthrough

R35 把 R34 的红色删除层和产品态分开：review mode 保留红色层给 GPT/Codex 审核，product mode 默认隐藏这些层，只保留老师能理解的轻提示、工具分组、小教判断区和动作门说明。

五个固定场景：

## 课件入口找不到
- xiaojiao_judgement: 老师在找课堂派生物入口，优先定位右侧课件制作入口。
- problem_target: 3级课堂派生物入口
- diagnosis_entry: 右侧大屏草稿 / 课件制作入口
- tool_id: courseware_workspace
- slot_id: courseware_entry
- visible_result: 定位到右侧大屏草稿里的课件制作入口，不再跳到左下角流程关系。
- teacher_explanation: 这里先帮老师找到课件入口，只做入口定位，不生成正式课件。
- expected_ui_state: 右侧课堂派生物区域可见，课件制作入口处于普通产品态提示。
- blocked: False
- action_gate_required: False

## 这段教案太乱
- xiaojiao_judgement: 这是内容组织问题，先由顶部小教判断区承接，再引导老师查看教学过程。
- problem_target: 4级内容组织问题
- diagnosis_entry: 顶部小教状态/判断区
- tool_id: prep_notebook
- slot_id: xiaojiao_task_state
- visible_result: 先定位到顶部小教状态/判断区，提示教学过程需要整理，再由老师决定具体跳到哪段。
- teacher_explanation: 不能把内容混乱误判成平台壳层问题；入口在顶部，目标是4级教案正文组织。
- expected_ui_state: 顶部小教判断区给出整理方向，正文仍保持预览态，不自动改写。
- blocked: False
- action_gate_required: False

## 帮我生成大屏
- xiaojiao_judgement: 老师想看课堂大屏候选，当前只允许预览草稿。
- problem_target: 3级课堂派生物预览
- diagnosis_entry: 右侧大屏预览
- tool_id: classroom_display_preview
- slot_id: classroom_display_screen
- visible_result: 定位到右侧大屏预览/大屏草稿；只展示预览态，不导出、不生成正式课件。
- teacher_explanation: 这里可以看大屏草稿方向，但不触发真实生成和导出。
- expected_ui_state: 右侧大屏预览区域可见，状态为 preview_only=true。
- blocked: False
- action_gate_required: False

## 评价表怎么没有
- xiaojiao_judgement: 评价维度缺失，需教师先确认评价依据。
- problem_target: 3级依据与评价
- diagnosis_entry: 右侧评价表预览
- tool_id: source_evidence
- slot_id: assessment_rubric
- visible_result: 定位到右侧评价表预览，并显示 blocked：评价维度需教师确认。
- teacher_explanation: 评价表不能凭空补齐；先显示缺口，再等老师确认维度。
- expected_ui_state: 评价表预览保留 blocked 说明，不能假装已生成。
- blocked: True
- action_gate_required: True

## 我要保存这个课包
- xiaojiao_judgement: 这是正式动作请求，必须进入教师确认门，当前只显示已导出/保存说明样式。
- problem_target: 动作门 / 保存导出归档
- diagnosis_entry: 右侧保存/导出确认门
- tool_id: teacher_action_gate
- slot_id: package_save_gate
- visible_result: 定位到右侧保存/导出说明；当前只是预览说明，不能写入正式课包。
- teacher_explanation: 这里不是实际保存，而是告诉老师当前课包仍在预览态，R40 前不能正式应用。
- expected_ui_state: 右侧动作门说明可见，保存按钮保持 blocked 或 preview_only。
- blocked: True
- action_gate_required: True

边界：preview_only=true；formal_apply_allowed=false；不接 runtime/provider/model；不写数据库/飞书/记忆；不真实保存/导出/归档。
