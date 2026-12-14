# 功能清单（Function Tree）— 建筑工程实验室管理系统

> **全体系唯一锚点。** 需求、流程、设计、测试都引用这里的 ID。
> 不在这里的 ID 是悬空引用，L5 门会拦。**改功能，先改这份表。**

## 本仓角色

FastAPI 后端 —— 与 springboot / aspnetcore / rails 后端同构的家族成员，对接 lab PostgreSQL。
本表只登记**本仓要交付**的功能；模块编号与家族各后端仓对齐（M/F ID 跨仓同义）。

## 编号规则

| 层级 | 名称 | 格式 | 含义 |
|---|---|---|---|
| 一级 | 功能模块 | `M01` | 业务域边界，通常对应一级菜单 |
| 二级 | 功能 | `M01.F01` | 一个完整业务步骤 / 独立闭环流程 / 数据管理页面 |
| 三级 | 功能子项 | `M0x.F0y.I0z` | 技术交付单元 / 权限挂载点。对应一个 API 接口、页面组件、图表区块或权限控制点 |

**硬规则**

1. 编号单调递增，永不复用。废弃改状态，不删行。
2. 子项编号必须以父级为前缀。
3. 一个子项 = 一个权限点。权限码即 ID，不另起一套编码。
4. 拆不出子项的功能 → 它其实是子项，往上并。子项超 20 个 → 它其实是模块，往下拆。

**状态**：`规划` | `开发中` | `已上线` | `已废弃`
**子项类型**：`页面` | `标签页` | `查询` | `按钮` | `报表` | `接口`
**交付**：`前端+后端` | `仅前端` | `仅后端` | `后端`

---

## 模块总览

| 模块 ID | 模块名称 | 说明 | 状态 |
|---|---|---|---|
| M00 | 租户管理 | 当前用户关联租户列表、登录选租户、切换租户 | 已上线 |
| M01 | 认证管理 | 权限管理（RBAC/动态菜单）、认证（登录/SSO/JWT） | 已上线 |
| M02 | 资源管理 | 合同管理 | 已上线 |
| M03 | 试验过程管理 | 接样 → 任务分配 → 数据录入 → 报告审核 → 批准 → 发放 → 归档 | 已上线 |
| M04 | 基础数据 | 型号/规格/等级/牌号维护 | 已上线 |
| M05 | 数据统计 | 报告汇总表（按报告名称） | 已上线 |
| M06 | 检测能力 | 检测专项/项目/参数/标准/计算方法/技术要求/报告名称/参数界面 | 已上线 |

---

## M00 租户管理

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M00.F01 | 当前用户会话 | 当前用户信息 + 关联租户列表 + 当前选中租户 | 已上线 |
| M00.F02 | 登录选租户 | 登录后选择租户，换发携带 tenant_id claim 的 token | 已上线 |

### M00.F01 当前用户会话

| 子项 ID | 名称 | 类型 | 交付 | 说明 | 状态 |
|---|---|---|---|---|---|
| M00.F01.I01 | 当前会话 | 接口 | 前端+后端 | GET /api/auth/me：user + 关联租户列表 + currentTenantId（token tenant_id claim，缺省 TENANT-001），镜像 lab-springboot | 已上线 |

### M00.F02 登录选租户

| 子项 ID | 名称 | 类型 | 交付 | 说明 | 状态 |
|---|---|---|---|---|---|
| M00.F02.I01 | 选租户换发 | 接口 | 前端+后端 | POST /api/auth/switch-tenant：校验租户归属后换发携带 tenant_id claim 的 token，镜像 lab-springboot | 已上线 |

## M01 认证管理

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M01.F04 | 权限管理 | RBAC 角色权限、路由守卫、权限指令、动态菜单（身份平台下发） | 已上线 |
| M01.F05 | 认证管理 | 用户名+密码登录 + SSO 统一登录（对接身份平台），JWT 签发与校验 | 已上线 |

### M01.F04 权限管理

| 子项 ID | 名称 | 类型 | 交付 | 说明 | 状态 |
|---|---|---|---|---|---|
| M01.F04.I01 | 动态菜单 | 接口 | 前端+后端 | GET /api/auth/menus：按角色下发导航树（5 根节点，镜像 lab-springboot） | 已上线 |
| M01.F04.I02 | 权限集 | 接口 | 前端+后端 | GET /api/auth/permissions：RBAC 权限串列表（admin 全量 11 项） | 已上线 |
| M01.F04.I03 | 路由守卫（未登录/无权限拦截） | 标签页 | 前端+后端 | 前端路由守卫 useRequireAuth 钩子（react/vue 仓实现）；后端仓 BASE 登记仓内未挂 entry，react/vue 仓 useRequireAuth 5+ 处引用作为产品线 anchor | 开发中 |
| M01.F04.I04 | 动态菜单（lab 侧边栏） | 标签页 | 前端+后端 | 前端 useSidebarContainer 钩子锚点（nextjs 仓 `<aside>` 实现），无后端端点对应 | 开发中 |

### M01.F05 认证管理

| 子项 ID | 名称 | 类型 | 交付 | 说明 | 状态 |
|---|---|---|---|---|---|
| M01.F05.I01 | 密码登录 | 接口 | 前端+后端 | POST /api/auth/login：用户名+密码校验，签发 access/refresh token + 租户列表 | 已上线 |
| M01.F05.I02 | SSO 跳转 | 接口 | 前端+后端 | GET /api/auth/sso/authorize：RFC 6749 §10.12 标准 state（前端生成、原样透传 saas 回显、前端比对），forward saas POST /api/v1/oauth/authorize 拿 code | 已上线 |
| M01.F05.I03 | SSO 回调 | 接口 | 前端+后端 | POST /api/auth/sso/callback：saas POST /api/v1/oauth/token 用一次性 code 换 token，再 /me/whoami + /me/tenants 拿 user/membership 信 saas；首次 SSO 按 email upsert 到 lab directory；state 校验在前端回跳比对 | 已上线 |
| M01.F05.I04 | 刷新 token | 接口 | 前端+后端 | POST /api/auth/refresh：lab refresh token 是 HS256 JWT（typ=refresh），内嵌 saas refresh token；调 saas POST /api/v1/oauth/token grantType=refresh_token 续，再签新 lab JWT | 已上线 |
| M01.F05.I05 | 登出 | 接口 | 前端+后端 | POST /api/auth/logout：无状态 JWT 服务端无 session，前端清存储 | 已上线 |

## M02 资源管理

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M02.F01 | 合同管理 | 合同 CRUD、工程信息维护 | 已上线 |

### M02 子项（REQ-2026-005 批4 拆分）

| 子项 ID | 名称 | 归属功能 | 状态 |
|---|---|---|---|
| M02.F01.I01 | 合同 CRUD（list keyword/status 过滤 + tenant 收口 + 业务码不可改 + 404） | M02.F01 | 已上线 |

## M03 试验过程管理

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M03.F01 | 接样管理 | 接样单 CRUD、报告类别关联、流程状态 | 已上线 |
| M03.F02 | 任务分配 | 接样提交后安排检测人员/计划日期，提交进入数据录入 | 已上线 |
| M03.F03 | 数据录入 | 样品检测数据录入 | 已上线 |
| M03.F05 | 报告审核 | 报告审核流程 | 已上线 |
| M03.F06 | 报告批准 | 报告批准流程 | 已上线 |
| M03.F07 | 报告发放 | 报告发放流程 | 已上线 |
| M03.F08 | 报告归档 | 报告归档流程 | 已上线 |
| M03.F09 | 接样单详情 | 接样单查看（接样信息+样品信息+检测数据） | 已上线 |

### M03 子项（REQ-2026-005 批4 拆分；REQ-2026-006 批5 追加）

| 子项 ID | 名称 | 归属功能 | 状态 |
|---|---|---|---|
| M03.F01.I01 | 接样单 CRUD（contractId FK 校验 404 + 流程默认值 receiving/[]/"" + 三态 filter + 部分更新 + 业务码不可改） | M03.F01 | 已上线 |
| M03.F01.I02 | 样品 CRUD + ext 整体替换补录（receiptId FK 校验 404 + keyword/receiptId 过滤） | M03.F01 | 已上线 |
| M03.F09.I01 | 接样单详情面（GET receipt 全字段 + samples 按 receiptId 清单，检测数据归批5） | M03.F09 | 已上线 |
| M03.F01.I03 | 接样阶段流转 act（POST /api/receipts/receiving/act：SUBMIT 上链推进、RETURN 无前驱拒、WITHDRAW 撤回自转移写 history） | M03.F01 | 已上线 |
| M03.F02.I01 | 任务分配（PUT /api/receipts/{id}/task：三字段 None 跳过 + updatedAt 恒刷；仅 RECEIVING 推进 task_assignment 且 history operator=assigneeName；任何 stage 可 assign） | M03.F02 | 已上线 |
| M03.F02.I02 | 任务分配阶段 act（POST /api/receipts/assigning/act） | M03.F02 | 已上线 |
| M03.F03.I01 | 检测记录管理（/api/test-records 6 端点：envelope page??1/pageSize??20 + sampleId 过滤 + TR- 前缀 + verdict 改判 + 业务键 sample_id 不可改） | M03.F03 | 已上线 |
| M03.F03.I02 | 数据录入阶段 act（POST /api/receipts/data-entry/act） | M03.F03 | 已上线 |
| M03.F05.I01 | 审核阶段 act（POST /api/receipts/review/act） | M03.F05 | 已上线 |
| M03.F06.I01 | 批准阶段 act（POST /api/receipts/approve/act） | M03.F06 | 已上线 |
| M03.F07.I01 | 发放阶段 act（POST /api/receipts/issuance/act） | M03.F07 | 已上线 |
| M03.F08.I01 | 归档特例 act（POST /api/receipts/archived/act：仅 SUBMIT 自转移 audit，reason 缺省 archived: post-archive audit；非 SUBMIT 拒） | M03.F08 | 已上线 |
| M03.F09.I02 | 流程历史（GET /api/receipts/{id}/history：miss 404、空/坏 JSON → []；条目六键恒在、reason null→""） | M03.F09 | 已上线 |

## M04 基础数据

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M04.F06 | 型号维护 | 官方数据码表维护，列表按检测专项过滤 | 已上线 |
| M04.F07 | 规格维护 | 官方数据码表维护，列表按检测专项过滤 | 已上线 |
| M04.F08 | 等级维护 | 官方数据码表维护，列表按检测专项过滤 | 已上线 |
| M04.F09 | 牌号维护 | 官方数据码表维护，列表按检测专项过滤 | 已上线 |

### M04 子项（REQ-2026-004 批3 拆分，编号本仓首拆）

| 子项 ID | 名称 | 归属功能 | 状态 |
|---|---|---|---|
| M04.F06.I01 | 型号码表 CRUD（list 按检测专项+keyword 过滤 + tenant 收口 + 默认值 + 部分更新 + 404）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M04.F06 | 已废弃 |
| M04.F07.I01 | 规格码表 CRUD（同构）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M04.F07 | 已废弃 |
| M04.F08.I01 | 等级码表 CRUD（同构）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M04.F08 | 已废弃 |
| M04.F09.I01 | 牌号码表 CRUD（同构）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M04.F09 | 已废弃 |

## M05 数据统计

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M05.F01 | 报告汇总 | 按报告类别输出试验报告汇总表 + 仪表盘统计 | 已上线 |

### M05 子项（REQ-2026-007 批6 拆分）

| 子项 ID | 名称 | 归属功能 | 状态 |
|---|---|---|---|
| M05.F01.I01 | 报告汇总表（GET /api/summary：ALL/类别/日期界过滤 + commission_date DESC 排序 + 六列行 null→""） | M05.F01 | 已上线 |
| M05.F01.I03 | 核心指标卡（todayTestCount 本地今日前缀 + qualifiedRateByMaterial 码表关键词 + reportOutputByStatus 三桶） | M05.F01 | 已上线 |
| M05.F01.I04 | 任务漏斗（funnelByStage 六段，testing/reporting 按 reportCode 有无分桶） | M05.F01 | 已上线 |
| M05.F01.I06 | 仪表盘基础（contractCount/receiptCount/sampleCount + reportCountByStatus 三桶 + pendingTaskCount） | M05.F01 | 已上线 |

## M06 检测能力

| 功能 ID | 功能名称 | 说明 | 状态 |
|---|---|---|---|
| M06.F01 | 检测专项 | 检测能力字典根 CRUD | 已上线 |
| M06.F02 | 检测项目 | 检测项目 CRUD + 专项/参数关联 | 已上线 |
| M06.F03 | 检测参数 | 检测参数 CRUD + 标准/参数关联 | 已上线 |
| M06.F04 | 检测标准 | 检测标准 CRUD（含状态：active/superseded/draft） | 已上线 |
| M06.F05 | 计算方法 | 计算方法维护（复合主键，算法类型 + 公式） | 已上线 |
| M06.F06 | 技术要求 | 技术要求维护，按四维度匹配 | 已上线 |
| M06.F07 | 报告名称 | 报告名称 CRUD + extFields 模板 + 关联标准/参数 | 已上线 |
| M06.F08 | 参数界面 | 参数界面维护 + 参数↔界面 link | 已上线 |

### M06 子项（REQ-2026-003 批2 拆分，编号本仓首拆）

| 子项 ID | 名称 | 归属功能 | 状态 |
|---|---|---|---|
| M06.F01.I01 | 检测专项 CRUD（list Page 包裹 + keyword 过滤 + 默认值 + 部分更新 + 404）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F01 | 已废弃 |
| M06.F02.I01 | 检测项目 CRUD；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F02 | 已废弃 |
| M06.F02.I02 | 专项↔项目 + 项目↔参数关联（link upsert / unlink 幂等 / list 过滤）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F02 | 已废弃 |
| M06.F03.I01 | 检测参数 CRUD（aliases jsonb + sourceType 过滤）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F03 | 已废弃 |
| M06.F03.I02 | 标准↔参数关联；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F03 | 已废弃 |
| M06.F04.I01 | 检测标准 CRUD（status 过滤 active/superseded/draft）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F04 | 已废弃 |
| M06.F04.I02 | 项目↔标准关联（role 维度）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F04 | 已废弃 |
| M06.F05.I01 | 计算方法复合主键 CRUD + 双键过滤；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F05 | 已废弃 |
| M06.F06.I01 | 技术要求三键 CRUD + 四维过滤 + tenant 收口；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F06 | 已废弃 |
| M06.F07.I01 | 报告名称 CRUD + extFields jsonb 模板；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F07 | 已废弃 |
| M06.F07.I02 | 报告名称三关联家族（项目/参数/标准，standard 带 role）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F07 | 已废弃 |
| M06.F08.I01 | 参数界面 CRUD + config jsonb；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F08 | 已废弃 |
| M06.F08.I02 | 参数↔界面 link（link 行 config jsonb）；2026-12-14 标记 已废弃（ADR-0061 人裁：M06/M04 收敛 rules 仓，REQ-2026-044 批② 本仓 route 面摘除，前端直连 rules） | M06.F08 | 已废弃 |

---

## 已废弃功能子项

> 所有 `已废弃` / `已迁移` 状态的功能子项统一汇总到这里，**按子项 ID 顺序排列**。本节只收 I 级。

| 子项 ID | 名称 | 模块归属 | 迁移去向 | 状态 |
|---|---|---|---|---|

（暂无）

---

## 维护约定

- 谁改功能，谁改表，同一个 commit。
- `规划` → `开发中`：必须先有需求文档引用它。
- 开发中 → 已上线：L5 会警告它缺设计映射与测试引用。警告不阻断，由人裁量。
- 本仓初始拆到 **M/F 级**；I 级等第一个需求落地时，按该需求涉及范围再拆（避免一次性虚构 60+ 子项）。
