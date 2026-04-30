# PCIe 知识地图 (MOC)

PCIe 相关笔记的导航页。按概念/主题组织，每个条目指向协议定义 + 硬件实现 + 理解笔记的三角。

## 目录说明

| 子目录 | 内容 |
|--------|------|
| `protocol/` | PCIe 协议规范（Base Spec 等标准文档的索引笔记） |
| `databook/` | 控制器 IP 文档（DWC Databook 等实现文档的索引） |
| 根目录 | 理解型笔记 — 串联协议和实现，用自己的话解释一个主题 |

## 知识清单

### 中断

| 笔记 | 类型 | 覆盖 |
|------|------|------|
| [[msi-msix]] | 理解型 | MSI/MSI-X 原理、协议→DWC 实现映射、调试要点 |

### 协议规范

| 笔记 | 类型 |
|------|------|
| [[pcie-base-spec-6.0.1]] | 索引型 — PCIe 6.0.1 Base Spec |

### 控制器 IP

| 笔记 | 类型 |
|------|------|
| [[dwc-pcie-ctl-dm-databook]] | 索引型 — Synopsys DWC PCIe DM Controller v6.00a |

## 待整理的知识点

以下主题已定位到协议和 Databook 的具体章节，尚未写理解型笔记：

- [ ] **TLP 格式** — Spec Ch.2 / Databook Ch.3.3-3.5
- [ ] **配置空间 & ECAM** — Spec Ch.6 / Databook Ch.3.6
- [ ] **电源管理 (ASPM / L1 Substates)** — Spec Ch.7 / Databook Ch.3.18
- [ ] **错误处理 (AER)** — Spec Ch.7.8 / Databook Ch.3.7 (RAS)
- [ ] **SR-IOV** — Spec Ch.9 / Databook Ch.3.20
- [ ] **iATU 地址转换** — Databook Ch.3.12（协议层面无对应，纯实现）
- [ ] **链路训练 (LTSSM)** — Spec Ch.4 / Databook Ch.3.2
- [ ] **Flit Mode vs Non-Flit Mode** — Spec Ch.2 / Databook Ch.3.10
- [ ] **DMA / HDMA** — Databook 专门章节
