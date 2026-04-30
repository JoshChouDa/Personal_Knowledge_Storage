# DWC Databook Ch.11 — Automotive（p691-698）

## 一句话总结
DWC 控制器在车规芯片场景下的特殊功能——Functional Safety (FuSa) 中断、增强的诊断和可靠性特性，与你在 XP 车规 SOC 芯片中的应用直接相关。

## 标签
#pcie/databook #pcie/dwc-ch11 #pcie/automotive

## 来源
- 文档: [[dwc-pcie-ctl-dm-databook]] Ch.11, p691-698
- 版本: 6.00a, June 2022

## 笔记

### 章节结构

| 小节 | 页码 | 内容 |
|------|------|------|
| 11.1 Automotive Overview | p691 | 车规特性总结 |
| 11.2 Functional Safety | — | ISO 26262 相关的 FuSa 诊断 |
| 11.3 Safety Mechanisms | — | 双核锁步、ECC、BIST 等安全机制 |
| 11.4 Functional Safety Interrupt | p698 | FuSa 专用的中断通道 |

### 跨文档桥接

- FuSa 中断 → [[dwc-ch3-operations]] Ch.3.9 中断生成/接收 + [[dwc-ch3-operations]] Ch.3.7 RAS DES 的错误注入（可注入 FuSa 错误做测试）
- MSI/MSI-X 在车规场景下的特殊要求 → [[msi-msix]] 理解型笔记

## 相关笔记
- [[dwc-pcie-ctl-dm-databook]] — Databook 总索引
- [[dwc-ch3-operations]] — RAS DES 错误注入
- [[msi-msix]] — MSI/MSI-X 中断
