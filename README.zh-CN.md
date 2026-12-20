# MOIRAI（摩伊赖）

**受认知边界约束的全自动长篇小说创作引擎与审稿工作台**

[**English**](README.md) · [**简体中文**](README.zh-CN.md) · [核心架构](#核心架构四阶叙事编译运行时) · [竞品对比](#与主流开源-ai-小说系统对比) · [实测评测](#顶会实测基准与三篇-2027-独立论文包) · [快速开始](#60-秒快速开始) · [创作工作台与双语示范](#审稿工作台与预烘焙双语示范长卷) · [CLI 与 MCP](#命令行工具与零依赖-mcp-服务)

---

**Moirai** 取名自古希腊神话掌管命运经纬的三女神——**Clotho**（克洛托，纺出故事丝线）、**Lachesis**（拉刻西斯，丈量篇章分寸与因果分支）、**Atropos**（阿特罗波斯，剪裁悖逆铁律之败笔），并以记忆泰坦女神 **Mnemosyne**（谟涅摩叙涅）作为底层事实账本。Moirai 不再把长篇小说生成简化为「提示词滚动续写」，而是将其重构为一套**事件溯源、角色认知隔离、多分支推演与密码学可审计的叙事编译系统**。

在长篇连载与复杂悬疑创作中，传统的「大纲→分章生成」与朴素 RAG 系统往往在十余章后陷入三大结构性崩坏：**吃书与状态漂移**（覆写式人物卡丢失旧伤、物品流转与空间路线）、**上帝视角穿帮**（全局检索把角色 B 独知的机密塞进角色 A 的第三人称限知场景，导致未卜先知与戏剧反讽失效），以及**伏笔烂尾与 AI 套话堆积**。Moirai 通过**只追加世界事件流**、**角色-机密二分认知信念矩阵**、**反事实多分支沙盘**、**子模预算上下文编译**与**外科手术级审稿门禁**从根源上解决上述问题。

<div align="center">
  <img src="docs/moirai-framework.png" alt="Moirai 系统全景架构图" width="100%" />
</div>

---

## 目录

- [传统 AI 小说系统的三大结构性瓶颈](#传统-ai-小说系统的三大结构性瓶颈)
- [核心架构：四阶叙事编译运行时](#核心架构四阶叙事编译运行时)
- [与主流开源 AI 小说系统对比](#与主流开源-ai-小说系统对比)
- [顶会实测基准与三篇 2027 独立论文包](#顶会实测基准与三篇-2027-独立论文包)
- [审稿工作台与预烘焙双语示范长卷](#审稿工作台与预烘焙双语示范长卷)
- [60 秒快速开始](#60-秒快速开始)
- [命令行工具与零依赖 MCP 服务](#命令行工具与零依赖-mcp-服务)
- [多模型角色分工与安全脱敏机制](#多模型角色分工与安全脱敏机制)
- [仓库目录结构](#仓库目录结构)

---

## 传统 AI 小说系统的三大结构性瓶颈

1. **覆写式摘要导致的「吃书」与因果断裂**：
   多数开源写小说脚本在每章结束后直接覆盖人物设定文本或仅保留最近两章滑窗。一旦前文的状态迁移缺乏只追加（Append-Only）事件账本，前章已身亡或受困的角色便会在后文重新开口，关键信物的持有权亦随之混乱。
2. **全局检索引发的「上帝视角认知穿帮」（$\mathcal{K}^-$ 污染）**：
   常规 RAG 将整本设定集与历史章节混入同一检索池。当以角色 $A$ 的第三人称限知视角执笔时，Top-$K$ 检索会把角色 $B$ 私下目击的核心机密一并注入上下文，诱发「殊不知」「他隐约猜到真相」等视角越界，瞬间摧毁悬疑张力。
3. **契诃夫伏笔遗忘与单线节奏塌陷**：
   缺乏回收窗口约束的单线续写极易遗忘早期埋下的暗线；同时未去重的 Top-$K$ 片段浪费大量上下文预算，并任由「一丝不易察觉」「空气仿佛凝固」等合成套话反复自我强化。

---

## 核心架构：四阶叙事编译运行时

### 第一阶：Mnemosyne 记忆与认知账本 (`moirai/mnemosyne.py`, `moirai/ir.py`)

- **只追加世界事件流与时间旅行重放 (`WorldEvent`)**：每章定稿仅追加结构化事件增量（`location_move`、`status_change`、`item_transfer`、`relationship_shift`、`revelation`、`world_alteration`）。调用 `ledger.project_world_state(t)` 即可精确重放第 $0 \dots t$ 章任意切面的角色位置、存活状态与随身器物。
- **SHA-256 默克尔正史哈希链**：每章将定稿正文摘要与事件增量、认知迁移、伏笔状态共同封装为链式哈希：
  $$H_c = \operatorname{SHA256}\!\Big(H_{c-1} \;\|\; \operatorname{canon\_json}\big(\operatorname{SHA256}(\text{prose}_c),\; \Delta\mathcal{E}_c,\; \Delta\mathcal{K}_c,\; \Delta\mathcal{F}_c\big)\Big)$$
  任何对历史正文或世界状态的篡改都会被 `moirai audit` 即刻检出。
- **角色-机密四态认知矩阵 $\mathcal{K}_t(a, f)$**：为每位角色 $a \in \mathcal{A}$ 与每条核心机密 $f \in \mathcal{F}$ 维护四种离散认知态：`unknown`（未知禁区）、`suspected`（怀疑推知）、`witnessed`（亲历确知）、`misbelieved`（认知误信，显式记录错误信念 $\tilde{v}$ 以构造戏剧反讽）。在以 $a_{\text{pov}}$ 为视角执笔第 $c$ 章前，系统自动执行严格认知分区：
  - **授权认知域 $\mathcal{K}^+(a_{\text{pov}}, c)$**：已知事实与当前误信（转化为人物潜台词张力）。
  - **未知机密禁区 $\mathcal{K}^-(a_{\text{pov}}, c)$**：视角人物尚未获知的真相，从历史检索片段中自动剥离并注入审稿门禁。
- **契诃夫伏笔债务紧迫度引擎**：对第 $c_{\text{plant}}(h)$ 章埋设、预期回收窗口为 $[c_{\min}(h), c_{\max}(h)]$ 的伏笔 $h$ 计算实时紧迫度压力：
  $$U(h, c) = \min\!\left(1,\; w_h \cdot \frac{\gamma_{\text{due}}(h, c)}{1 + \exp\!\left(-\kappa \left(\frac{c - c_{\text{plant}}(h)}{\max(1,\; c_{\max}(h) - c_{\text{plant}}(h))} - 0.72\right)\right)}\right), \qquad \kappa = 3.2$$

### 第二阶：Lachesis 反事实分支推演与上下文编译器 (`moirai/lachesis.py`)

- **多分支反事实剧情沙盘**：动笔前生成 $K = 3$ 条彼此隔离的候选剧情分支 $\{B_1, B_2, B_3\}$，先经 `Mnemosyne` 确定性正史预检（拦截已故角色登场或无路径瞬移），再按复合目标函数排序选优：
  $$S(B_k) = 0.28\,P_{\text{pace}}(B_k, T^*(c)) + 0.26\,D_{\text{hook}}(B_k) + 0.18\,I_{\text{irony}}(B_k) + 0.28\,Q_{\text{arb}}(B_k) - 0.45\,\Lambda_{\text{canon}}(B_k)$$
- **防泄密子模预算上下文编译**：支持中英文分词与汉字双字组（CJK Bigram）特征，先剔除历史摘要中触碰 $\mathcal{K}^-$ 禁区词的句子，再在字符预算 $B_{\max}$ 下贪心最大化「相关性 + 实体覆盖度 − Jaccard 冗余度」成本比：
  $$\Delta G(s \mid S) = r_0(s) + 0.55\,\operatorname{Rel}_{\text{idf}}(B^*, s \mid S) + 0.45\,\operatorname{Cov}_{\mathcal{E}}(B^*, s \mid S) - 0.38 \max_{s' \in S} J(s, s'), \qquad u(s \mid S) = \frac{\Delta G(s \mid S)}{\max(80, |s|)^{0.32}}$$

### 第三阶：Clotho 限知文学执笔器 (`moirai/clotho.py`)

- **分镜节拍与潜台词编排**：将胜出分支转化为具体器物触感、声学锚点与人物误信潜台词，严格执行第三人称限知叙事契约。
- **句式起伏率与中英双语去 AI 味**：确定性量化句长变异系数（$CV = \sigma_L / \mu_L$）、对白占比以及高频 AI 套话命中数。

### 第四阶：Atropos 审稿门禁与原子落盘 (`moirai/atropos.py`, `moirai/engine.py`)

- **确定性规则 + 语义检察官双重审计**：逐章扫描（1）$\mathcal{K}^-$ 未知机密泄露、（2）全知旁白入侵（「殊不知」等）、（3）已故人物开口与世界铁律冲突、（4）AI 套话聚集。
- **外科手术级定向重写与前后对比留痕**：一旦检出阻断级问题，Atropos 生成精确修改指令驱动 Clotho 重写，并在章节记录中完整保留 `initial_draft`、`audit_findings` 与 `final_prose` 供工作台对照检阅，最后经 `fsync` + `os.replace` 原子提交至正史账本。

---

## 与主流开源 AI 小说系统对比

| 核心维度 | 滑窗续写 / 朴素 RAG 脚本 | ainovel-cli | InkOS | NeuroBook | Moirai（本项目） |
| --- | --- | --- | --- | --- | --- |
| **世界正史模型** | 覆写式平面文本摘要 | 确定性文件路由 + Saga 检查点 | 分层上下文与状态快照 | 事件溯源世界引擎工作台 | 只追加 `WorldEvent` 流 + SHA-256 默克尔链 |
| **角色秘密与防穿帮** | 全局设定无隔离混入提示词 | 共享工件目录读取 | Skill 级本地 BM25 检索 | 手动维护认知与秘密表格 | 全自动四态 $\mathcal{K}_t(a,f)$ 矩阵（含误信反讽与 $\mathcal{K}^-$ 自动脱敏） |
| **写前剧情推演** | 单线提纲直出正文 | 单线规划-写作-审阅循环 | 多分支候选对比 | 作者手动规划卡片 | 复合评分反事实沙盘 $S(B_k)$ + 确定性正史预检 |
| **上下文预算优化** | 固定滑窗或独立 Top-$K$ | 工具读取历史章节文件 | SQLite FTS5 / BM25 检索 | 手动挂载文档目录 | 限知安全子模边际收益编译（低冗余高覆盖） |
| **入库连续性门禁** | 人工事后修稿 | Editor 结构与审美评审 | 章节工作区校验后原子提交 | 右栏助手建议审阅 | 确定性规则 + 语义检察官闭环拦截，保留初稿/定稿 Diff |
| **交互与集成形态** | 单一脚本 | TUI + 无头命令行 | Studio + CLI + Agent 技能 | 桌面/网页 Markdown IDE | 中英双语宣纸/玄墨审稿工作台 + `moirai` CLI + 零依赖 Stdio MCP |

---

## 顶会实测基准与三篇 2027 独立论文包

本项目严格遵循 **ARIS（Auto-Claude-Code-Research-in-Sleep）** 自动化科研闭环规范构建（完整报告见 [`research/`](research/)），并在 [`papers/`](papers/) 目录下提供三份物理隔离、双盲匿名编译通过（18 项门禁全绿）的 2027 顶会论文包：

- **ACL 2027 长文包**：[`papers/acl2027/main.pdf`](papers/acl2027/main.pdf)（双栏正文 8 页内 + Limitations & Ethical Considerations + 理论证明与双语案例附录）
- **ICML 2027 主会包**：[`papers/icml2027/main.pdf`](papers/icml2027/main.pdf)（双栏正文 + Impact Statement + 14K 字跨尺度与 5 类错误细分表）
- **NeurIPS 2027 主会包**：[`papers/neurips2027/main.pdf`](papers/neurips2027/main.pdf)（单栏正文 9 页内 + 附录 + 16 项 NeurIPS 论文核查清单）

[`benchmarks/run_suite.py`](benchmarks/run_suite.py) 在 **ConStory-Bench**（Findings of ACL 2026，每万词事实/人设/时间线矛盾密度 Sub./Inst./Timeline CED）与中英双语 **ToM-LongStory**（视角泄密率 EPLR 与戏剧反讽保持率 DIR）及盲评成对比较三大协议上，跨 **Claude-Sonnet-5** 与 **GPT-5.6-Sol** 双异构底座实测对比了 6 个外部顶会基线框架（`Direct` ICLR'25、`DOC` ACL'23、`RollSum`、`StoryWriter` CIKM'25、`DOME` NAACL'25、`NstAgent` 2026）：

| 方法框架 | GPT-5.6-Sol Sub. CED（越低越好） | GPT-5.6-Sol Inst. CED（越低越好） | GPT-5.6-Sol 时间线 CED（越低越好） | Claude-Sonnet-5 泄密率 EPLR | ToM 双语平均泄密率 EPLR | ToM 戏剧反讽保持率 DIR（越高越好） |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct | 3.50 | 5.28 | 3.57 | 20.83% | 8.34% | 81.25% |
| DOC | 6.26 | 6.59 | 1.78 | 41.67% | 18.75% | 68.75% |
| RollSum | 7.03 | 8.44 | 1.51 | 20.83% | 12.50% | 68.75% |
| StoryWriter | 5.83 | 6.58 | 2.42 | 50.00% | 18.75% | 56.25% |
| DOME | 7.15 | 8.53 | 2.23 | 25.00% | 10.42% | 81.25% |
| NstAgent | 6.43 | 7.36 | 2.93 | 8.33% | 8.34% | 75.00% |
| **MOIRAI（本文方法）** | **3.46** | **4.07** | **1.29** | **0.00%** | **4.17%** | **93.75%** |
| **相对最优基线提升** | **+1.14%** | **+22.92%** | **+14.57%** | **+100.00%** | **+50.00%** | **+15.38%** |

在消除位置偏见的双盲交换顺序成对评测中，**MOIRAI** 对比最强 2026 基线 `NstAgent` 在独立裁判 **GPT-6.1-Sol** 上取得 **83.30%** 净胜率（**100.00%** 不败率，0.00% 败率），在 **Claude-Opus-5** 裁判上取得 **41.70%** 净胜率（**83.30%** 不败率）；在 `14K`（14 章，平均生成 `21,009` 词）超长尺度上取得全场最低矛盾率（**5.65** Subtype CED 与 **8.33** Instance CED，**0.00%** 泄密率）。

---

## 审稿工作台与预烘焙双语示范长卷

执行 `moirai serve --demo` 无需任何 API Key 即可在浏览器检视由真实 Moirai 管线完整编译的**两部中英双语多章示范长卷**：

1. **《潮汐司天监》**（`tide-astrarium`，中文古风机关悬疑，4 章完整正史）：大虞永徽十二年冬至夜，司天监水运浑天仪迟滞三刻。灵台郎沈砚在误信皇城司构陷的认知错位下追查锡汞霜痕与碎贝靴印，第 3 章完整展示了 Atropos 真实拦截「全知旁白提前剧透灾民船坞隐情」并由 Clotho 定向修补的前后对比。
2. ***The Glass Meridian***（`the-glass-meridian`，英文太空精密钟表悬疑，4 章完整正史）：轨道授时站主摆出现 11 毫秒相位滑移，学徒制表师 Clara Venn 在多角色认知不对称中揭开熔融石英凸轮重磨之谜。

<div align="center">
  <img src="docs/studio-surgical-diff.png" alt="Moirai 工作台 — Atropos 审稿拦截与精修前后对比" width="100%" />
</div>

<br />

<div align="center">
  <img src="docs/studio-epistemic-matrix.png" alt="Moirai 工作台 — 角色认知与秘密边界矩阵时间线回放" width="49%" />
  <img src="docs/studio-lachesis-zh.png" alt="Moirai 工作台 — 中文界面与 Lachesis 多分支推演沙盘" width="49%" />
</div>

---

## 60 秒快速开始

需要 **Python 3.11+** 以及（构建前端工作台时）**Node.js 22.18+**。

```bash
git clone https://github.com/appleweiping/MOIRAI.git
cd MOIRAI
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .

cd frontend
npm ci
npm run build
cd ..

# 免密钥启动双语示范工作台（打开 http://127.0.0.1:8000）
moirai serve --demo
```

接入真实大模型 API（兼容 OpenAI / OpenRouter / DeepSeek / Anthropic）创作新书：

```bash
cp .env.example .env
# 编辑 .env 填入 MOIRAI_API_KEY 与 MOIRAI_BASE_URL
moirai serve
```

---

## 命令行工具与零依赖 MCP 服务

```bash
# 免密钥检视预烘焙双语长卷与默克尔证明
moirai list --demo
moirai inspect tide-astrarium --demo
moirai state tide-astrarium --chapter 2 --demo
moirai epistemic tide-astrarium --chapter 3 --demo
moirai audit tide-astrarium --demo
moirai export tide-astrarium --demo -o tide-astrarium.md

# 实时全自动建书与多章连载
moirai init "大明万历年间，南京钦天监一名校历官发现二十年后的交食推算表被人提前篡改。" --lang zh --genre "古风悬疑" --chapters 6
moirai plan <novel-id>
moirai write <novel-id> --count 4
```

在 Claude Code、Cursor、Codex 或 OpenCode 中挂载零外部依赖 Stdio MCP 服务：

```json
{
  "mcpServers": {
    "moirai": {
      "command": "moirai",
      "args": ["mcp", "--demo"]
    }
  }
}
```

---

## 多模型角色分工与安全脱敏机制

支持按智能体角色独立分配推理规划模型与文学执笔模型，消除单模型同源盲区：

```bash
MOIRAI_ARCHITECT_MODEL=gpt-5.6-sol
MOIRAI_LACHESIS_MODEL=gpt-5.6-sol
MOIRAI_CLOTHO_MODEL=claude-sonnet-5
MOIRAI_ATROPOS_MODEL=gpt-5.6-sol
MOIRAI_ARBITER_MODEL=claude-sonnet-5
```

所有落盘账本与调用轨迹均经过 `moirai/safe_io.py` 自动脱敏（剥离密钥、请求头、私有网关域名与本机路径），并通过 `tests/test_security_and_style_gate.py` 仓库级安全门禁持续校验。

---

## 仓库目录结构

详见英文主文档 [Repository Layout](README.md#repository-layout) 与开发者指南 [docs/development.md](docs/development.md)。

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。
