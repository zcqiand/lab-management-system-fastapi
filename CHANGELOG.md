# 更新日志

格式照 `v<MAJOR>.<MINOR>.<PATCH>-<YYYYMMDD>`（tag 即放行：全量回归绿后打 tag）。

历史版本（tag 底账，明细见 git log）：

未发版记录：

- `test(contracts-receipts)`（2027-01-01，未发版）— **ORDER BY updated_at 假红根修（Windows 15.6ms 时钟 tick 撞同刻）**：`test_contracts_receipts.py` 三处背靠背建行（C-01/02/03、REC-A/B、REC-F1/F2）+ 一处 samples（S-1/S-2）创建步间插 `sleep(0.05)` 跨 tick，updated_at/created_at 严格递减→创建序即 DESC 序；生产排序语义（家族镜像 ORDER BY updated_at DESC, code ASC）零改动。红证在案 `_work/2027-01-01-orderby-fake-red-evidence.log`（`index 0 diff: 'C-02' != 'C-03'`）；修后全文件 3 连绿 + 全门 L0-L5 exit 0（76/76）。
- `v0.1.9-20261217`（2026-12-17）— fix+refactor: contract-baseline 接线 + CT 双闸解堵（timestamptz×StrictStr + 幻影列 42703）+ entities 真库 regen 收口（挂账 5.146①）
- `v0.1.4-20261011`（2026-10-11）— chore(retire): LAB_AUTH_DEV_PASSWORD 退役——原生登录代理 saas IdP (REQ-2026-023)
- `v0.1.3-20261006`（2026-10-06）— chore(env): 补 .env.example/.env.test 两件套——5.104 L0.5 三件套对齐
- `v0.1.2-20261002`（2026-10-02）— fix(deploy): httpx 升进主依赖——v0.1.1 首航第二例传递缺口
- `v0.1.1-20261002`（2026-10-02）— fix(deploy): sqlalchemy/psycopg2 升进主依赖——镜像 saas 仓首航事故预防性修复
- `v0.1.0-20261002`（2026-10-02）— docs(req): REQ-2026-008 根路径跳转 Swagger 对齐文档——功能影响 0（基础设施端点不进树，待评审）

## [Unreleased]

- **shared 5.147 分页 @doc 校准镜像（2027-01-01，shared 0888649）**：gen-shared regen
  生成物（op/model 描述注释面漂移，纯描述零线格式）；shared 侧通用 `Page<T>` 中性化 +
  切片域 8 op 语义落定见 shared CHANGELOG 正典条。


- fix(menus): **菜单五语映射补全——ja/tw/de/es 空菜单修复（2026-12-31，alice-ja 空菜单实付）**——saas 侧 2026-12-28 起 per-locale oauth client 六语齐全（`lab-management-tw/en/ja/de/es`），但本仓 B 案镜像只接了 en 腿：`app_code_for_locale` 只映射 en→`lab-management-en` 其余回 base，ja/tw/de/es 用户菜单全空（zh 幸存=base 键、en 幸存=en 腿，与「目前就中文和en可以」吻合）。修复三处（正典=lab-nextjs menu-snapshot.ts 逐字镜像，springboot 7fc4f72 同形状）：①`app_code_for_locale` 吃全标签——zh-tw/zh-tw- 前缀→`-tw`，en/ja/de/es 精确或 `-` 前缀→对应孪生键，其余→base（`impl/menu_cache.py`，新增 `PER_LOCALE_APP_CODES` 全集常量）；②`_cache_menus` 双键扩六键（base+`PER_LOCALE_APP_CODES`，saas 缺键如实存空树 as-hit 不跨键 fallback）；③`_menus_app_code_from` 删 `split("-")[0]` 截断——AL 头首段全标签透传（zh-TW 被截成 zh 则 tw 键永远选不中，第二处伤）。TDD：红证 gate L4 FAIL 2026-12-31T21:34（三新测全红：映射/头透传/六键落存）；ruff ARG001 修测试形状（自建 app 不吃 app_client fixture）按「旧实现×修正测试」重取真红 2026-12-31T21:36 出红。新测 3 例，L0-L5 全绿。兄弟仓同步清单：本批八仓已收官——springboot 7fc4f72 / aspnetcore 45936b5 / nextjs 81a5c06 / kotlin 50327c3 / go 21171f6 / laravel 05a98f8 / django fc21aa9 / rails 8b78a35；本仓为第九仓收官。另挂账：`tests/test_contracts_receipts.py` 两例 ORDER BY updated_at DESC 排序断言在本机 Windows 粗时钟下创建序撞 update 同刻（contract_code tie-break 翻序），全门偶发假红，重跑即绿——属本仓既有 flake 与本批无关，真修（now_iso 精度/tie-break 语义）另批。

- feat(menus): **菜单 i18n B 案镜像波——快照双树 + app_code_for_locale + Accept-Language 选键（2026-12-29，正典=lab-nextjs menu-snapshot.ts / menus route；springboot bf5cd6d / aspnetcore e2c12f2 / rails 1976364 同批镜像）**——四面：①`impl/menu_cache.py`：`LAB_APP_CODE`/`LAB_APP_CODE_EN` 常量上收 + `app_code_for_locale(locale)`（en/en- 前缀大小写不敏感 → en 孪生键，其余含 None/空串/乱值 → base）；MenuSnapshotCache 改双树 `put(user_id, Record<appCode, tree>)` / `get(user_id, app_code)`（快照键缺失=miss 503 不跨键 fallback；MembershipSnapshotCache 不动）；②`impl/saas_client.py`：`list_my_menus_map` 无参 GET /api/v1/me/menus 拉全量 Record（出站不带 ?appCode=），`list_my_menus` 改委托旧签名保留；③`impl/auth_impl.py`：`auth_get_menus` 内解析 Accept-Language 首主子标签（逗号切首段→分号截→trim→按 `-` 截主子标签，`_menus_app_code_from` helper）→ 挑键，快照 miss 503 链不变；`_cache_menus` 双键落缓存（saas 缺键如实存空树 as-hit，不跨键 fallback）；`_LAB_APP_CODE` 常量上收彼处。契约零改动（Accept-Language 是行为扩展，默认无头=zh 全兼容），CT 同步面=0。TDD：红证=venv pytest ImportError collection 红（2026-12-29T01:15 gate exit 2）→ phase 出红区 → 实现 → 门 L0-L5 全绿（39 测试 + 全量）。
  - 兄弟仓同步清单：springboot/aspnetcore/rails 已先行（bf5cd6d/e2c12f2/1976364）；laravel/django/kotlin/go 随本波后续批次；lab-react/vue/angular 前端透传随 Task 9-11。

- chore(env): **LAB_CORS_ALLOWED_ORIGINS dev 白名单补 `http://localhost:5212`（lab-angular dev origin）**——截图审核批① CORS 家族同步波：lab-nextjs 3fb29d2 前置件先行，本笔按 L0.5 家族 synced key 同值契约回放六后端仓（example+local）；production 侧 `https://lab-angular.xiangru.uk` 早已在列，本笔仅 dev 面。兄弟仓同步清单：fastapi/go/kotlin/rails/springboot 同批（nextjs 已先行）。
- refactor(codegen): **entities 真库 regen 收口——TEXT 旧形状 + 幻影列 ext_fields 债清偿（2026-12-17 人批，挂账 5.146①）**——scaffold-entities.sh 对 migrated lab_dev（ext_fields 已摘、timestamptz 全族在位）重跑 sqlacodegen：timestamptz 列实体现标 `DateTime(True)`/`datetime.datetime`（836 行机械重写），幻影列消亡。regen 让实体说真话，暴露 impl 层 str 赋值四处 mypy 红 → 新增 `db_now_utc()`（UTC datetime），receipts_impl created_at/updated_at 显式写口五处接线（now_iso 保留给 flow_history 字符串面）；summary_impl 窄投影注释更新（幻影列已亡，窄投影作 N+1 防回退正确形状保留）。gate L0-L5 全绿（68 测试，DATABASE_URL=lab_test）。CT 双绿基线（run 50039711758）不受影响——wire 形状零改动，读路径 db_ts_iso 垫片仍兜 datetime→ISO。
- fix(business): **CT 基准对齐——真库 timestamptz 回 datetime 炸 DTO StrictStr + inspection_report_names 幻影列 ext_fields 炸 summary 42703（REQ-2026-046 双闸解堵批，2026-12-17）**——attempt-1 25 红根因①：lab_p2_test（shared drizzle migrate 建库）四业务表 created_at/updated_at 是 timestamptz，psycopg2 回 datetime，DTO StrictStr 校验炸（POST samples 404 是 createRealReceiptPair 前置链级联）；attempt-2 残 3 红根因②：summary 码表全量预载全实体 SELECT 带幻影列 ext_fields（真库无此列）炸 42703。修：①inspection_support 新增 db_ts_iso/db_ts_utc helper（datetime→ISO；str/None 透传，db_ts_utc 先归 UTC 保「created_at 存 UTC ISO 配 UTC 今日」原语义），contracts/receipts/samples/test-records 四 DTO + summary todayTestCount 接线；②summary 码表预载改窄投影 (code, summary_name)，幻影列不进 SELECT；③新增 tests/test_timestamptz_compat.py（scratch 四表 DROP 后按 shared 0000_target_ddl 真库形状重建 + 摘 ext_fields，CT 同形 5 测钉住两根因）。gate L0-L5 全绿（68 测试）。**遗留挂账：entities.py scratch schema 仍 TEXT 旧形状 + 幻影列，真库 regen（scaffold-entities.sh 对 migrated lab_dev）+ M06/M04 摘面 prune 另批**（regen 本笔已收口，摘面 prune 随下批）。
- ci(contract-baseline): 新增 contract-baseline job——本仓 vs lab-nextjs 基准一致性比对前置（REQ-2026-046 一体双闸之二，2026-12-15 人裁）——形状照 lab-laravel 正典（64e6822）机械换参：七服基座（saas IdP :5101 / lab-nextjs :5201 oracle / lab-rules :5214 真服 / 本仓 :5207），CT 全量 CONTRACT_TARGETS=nextjs,fastapi；deploy.needs 扩双闸 [test, contract-baseline]；uvicorn 直跑生成包（saas-fastapi contract-baseline 正典同款起服形状）。

- fix(deploy): **JWT_SIGNING_KEY 双源 reconcile——家族密钥单值收口波（2026-12-17，rules prod 401 事故扩散面收口）**——家族契约：JWT 签名密钥全家族单值，真源 = nextjs lab.env（openssl rand 生成仅存 VPS）。2026-12-17 rules 401 事故实证「各签发方独立随机密钥」是真故障模式（react 签发方 lab-springboot v0.1.60-20261217 / vue 签发方 lab-aspnetcore v0.2.43-20261217 已修，双链 live 验证 200）。本仓 deploy 脚本 fastapi.env DATABASE_URL 校验后、vhost 渲染前新增 reconcile 块（rules v0.1.6 / springboot 同款形状）：每次 deploy 读 nextjs lab.env 真值与 fastapi.env JWT_SIGNING_KEY 比对，不一致原位改写（容器随后重建即生效；改值后历史 token 全失效用户重登一次），行缺失则补行，同值 no-op 回显；nextjs lab.env 缺失 fail-fast 禁兜底（ADR-0019）。同步清单：rails/fastapi/kotlin/laravel/go/django 六签发方同形状同批；print 验签方 LAB_JWT_SECRET 变体（4cc0eaf 已在库，随 v0.1.6-20261217 tag 首次随 deploy 生效）；rules/springboot/aspnetcore 已在前批在案。
- chore(gen-shared): M06/M04 drop 过滤接入（REQ-2026-044 批④ ADR-0062 SSOT 回归 shared，2026-12-14）——shared 6b5b6a4 全量 spec 复活 M06/M04 面，本仓 gen 源改经家族单一 filter（shared scripts/codegen/filter-openapi.py --drop-tags 8 tag）裁回批②摘面形状，gen 面零 diff 维持。gate L0-L5 全绿（63 测试）。兄弟仓同步：8 后端栈同形状同批，swift/android/harmonyos 不进过滤波。
- docs(tree): **树镜像 descope——M06 F01-F08 + M04 F06-F09 17 镜像行翻已废弃（REQ-2026-044 批② sibling 同步批，ADR-0061 人裁凭证，2026-12-14）**——确定性变换脚本产 candidate+patch 文摘（suite _work/descope-transform.py），模型只做转录式小步 Edit（每段提案→--approve→单次 Edit，禁整文件单发 Write），byte-equal 终验；本仓措辞：route 面摘除，前端直连 rules。

- feat(contract)!: **M06/M04 接口面摘除——检测能力/基础数据全域收敛 rules 仓**（REQ-2026-044 批②，ADR-0061 2026-12-13 人裁）：8 域 17 镜像行废弃（M06.F01-F08 + M04.F06-F09，本仓树 I01 级收缩）。摘面清单：`app.py` 6 router 摘挂、`impl/` 6 域 impl 删除（calculation_methods/inspection_catalog/inspection_dictionary/param_interfaces/report_names/technical_requirements）+ 对应 6 测试文件删除、`inspection_support.py` 收缩为 auth 窄读三件（now_iso/require_login/current_tenant_or_default）、`entities.py` 19 实体类退役。**保留三件（B3 窄读 survival）**：InspectionReportNames 实体（receipts_category_fk 父行 + summary 窄读）；inspection_parameters/standards/specialties 以裸 `Table` 镜像进 metadata（create_all 建 scratch 表 + FK 解析），列形状对照 drizzle schema。**测试 FK 父行 raw SQL 直插**（`_mk_category`/`_mk_parameter`/`_mk_standard`/`_mk_report_name`，`engine.begin()` + ON CONFLICT DO NOTHING）；conftest `_seed` 收缩为 no-op。**gen-shared 重生成连带对齐**（shared 契约先前批早已定形，本仓补重生）：DTO 摘 `requirementCode`/`curingCondition`/`age`（shared migration 0002/0008 退役，rails 同款）、DTO 增必填 `ext` 缺省 `{}`（ADR-0056 同裁定）。全量 63/63 绿，门 L0-L5 exit 0。**镜像废弃提案 17 行 staged 待人 --approve**。兄弟仓同步清单：kotlin/laravel/go/django 同批照单回放（同批推进中）。

- fix(summary): **todayTestCount created_at 桶时区窗翻案——「今日」与渲染同钟（2026-12-10，1.B⑯ 批顺带核查实锤，rails 同族）**：`summary_impl` 取本机 `date.today()` 而 `created_at` 存 UTC ISO（`now_iso`）——+0800 机器 00:00-08:00 窗内两钟错位，新建单 created_at 日期（UTC 昨天）≠本机今日必漏计（窗内红例 `test_dashboard_today_counts_created_at_in_all_windows` delta 0≠1 实锤；既有 5 例是窗口免疫设计只测 testStartDate 桶，无证人）。修复=比较基准与渲染同钟：created_at 配 UTC 今日、test_start_date 业务日历日仍配本机今日。全量 110/110 绿、门 L0-L5 exit 0。**同面跨栈核查挂账**：springboot/aspnetcore/laravel/go/nextjs 同款两钟比较逐仓核查（随本批回放）。

- fix(auth): **1.B⑯ 三缺陷批② refresh 租户保留链（2026-12-10，六仓回放第二仓，nextjs 6517279 / rails c2e263b 镜像）**——修前 RT 不嵌 tenant_id（`JwtIssuer.issue_refresh` 两参，claim 恒空）+ refresh 只读 RT claim：每次刷新静默重置回快照首租户（switch-tenant 已选租户被冲掉）。修复四面：①`impl/security.py` `issue_refresh` 第三可选参 tenant_id（嵌 RT claim）+ `verify` 加 `ignore_expiration` 开关（verify_exp 取反透传 PyJWT）；②`impl/auth_impl.py` `_session` 发 RT 即嵌已选租户（login/callback/switch/refresh 全路径）+ `_retained_tenant`（链 1 Authorization 头 access claim ignoreExpiration 验签，陈旧/异签/伪造静默跳过 → 链 2 RT claim）+ `_refresh_current`（链 3 保留租户 ∈ 快照 membership 才生效，∉ 弃用落快照首租户；空快照 claim 仍生效）；③controller 免改——impl 经 get_context() 直读 Authorization 头（require_bearer 同缝）。TDD：test_auth_batch1 四新例红目击 4F（gate --only L4 取证 phase lock 正门出红→--to green）→ 27/27 绿 → 门 L0-L5 exit 0。**兄弟仓同步清单**：springboot/aspnetcore/laravel/go 四仓同缺陷回放（本批后续）；prod tag 部署随批尾。

- fix(deploy): deploy 脚本 CORS 补 lab-angular origin（2026-12-07 lab-angular prod 上线 CORS
  勘误批镜像，rails 392077b 同批）——两处：bootstrap printf 缺省值 + origin 级 reconcile
  loop 清单（本仓 loop rails 批已装，仅清单缺项）。prod 生效=VPS 手工 reconcile 随批
  （fastapi.env append + 容器 rm/run，OPTIONS 204 实测收口）；go.go.env 同批手工已收
  （债① 09667e9 同款）。dev 表（.env.example）不涉：家族 dev 表不含 angular dev origin。
  兄弟仓注记：lab-laravel 同债②实测定性翻转为**非缺口**（laravel 无显式白名单，框架
  HandleCors 默认 ACAO:* 全放行 + 请求头回显，lab-angular 直连本就可达，不改仓）。

- refactor(tech-req): 技术要求全链摘除租户面（2026-11-18 账 11 收链追补，照 nextjs 624c26d
  R6-3 同形——2026-11-09 人裁 tech_req 归全局共享，DB 无 tenant_id 列）。impl
  list/create/_scoped_row/get/update/delete 全链摘 tenant；entities.py 摘 tenant_id 列与
  idx_tech_req_tenant 索引（scratch 建库真源，session.get 全实体 SELECT 残留列必 42703）；
  DTO 面 tenantId 落 '' 占位（契约 required vs DB 无列矛盾挂账人裁）。测试同步全局语义：
  conftest 种子双行摘 tenant_id、test_tenant_isolation 改 test_global_catalog_visible_
  across_tenant_switch（切租户编目全见）。全量 105/105 绿。
- fix(tech-req): tech_req PK 扩维收链（账 11，V020 shared 0010_red_surge 镜像）——DB 变体列
  brand/model/spec/grade/sieve 已 NOT NULL DEFAULT ''（'' 哨兵=不限维度）进 8 列 PK、旧
  tech_req_brand/model/grade/spec_fk 四字典 FK 已撤。本仓 entities.py 是 scratch 库建库真源
  （create_all），四处镜像：① entities PK 3→8 列、四变体列 Mapped[str] NOT NULL server_default
  ''、四 FK 与两侧 relationship 同步摘（8 处）；② impl create 变体 null 归一 ''、dup 预查
  8 元组 identity（同 3 键不同变体组合=不同行）；③ _scoped_row 三键 API=精确命中变体族 '' 行
  （spring IdClass 便利构造子同裁定）；④ list order_by 变体族稳定序。conftest 种子行变体族
  对齐家族 DB 事实「变体行全 ''」（grade C30/C25 FK 形状种子随 FK 撤除失效）。
  +2 fnTest（归一/保留双面，M06.F06.I01）。全门 L0-L5 绿。
- chore(rename): 系统显示名统一（suite 全家族批）——「实验室管理系统」→「建筑工程实验室管理系统」；「身份平台」名称位（标题/品牌/包描述/UI 标签）→「SaaS 多租户多应用身份平台」，行文短称保留。同批兄弟仓同节奏提交。
