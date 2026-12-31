<p align="center">
  <img src="assets/paquidermus-logo-800.png" alt="Paquito, el elefante de Paquidermus, dentro de un hexágono, con el texto Paquidermus" width="340">
</p>

# LANDDY `.lnd`（`lnd-1.2`）

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-2ed3c6)](LICENSE)

[English](README.md) · [Español](README.es.md) · **简体中文**

一种**单一的纯文本 UTF-8 格式**，让人类与 AI 智能体以完全一致的方式理解内容——无需脆弱的 JSON/YAML 标点、无需附属元数据文件，也无厂商锁定。

- **交互式首页（新手 / 技术双模式，离线，严格 CSP）：** [index.html](index.html)
- **完整自文档百科（全部块类型、CLI、Skills、浏览器实时校验器、落地创意）：** [landdy-onepage.html](landdy-onepage.html)
- **浏览器查看器：** [conocimiento-wiki](https://github.com/vikingux/conocimiento-wiki)

## 5 秒示例（支持中文全角标点 `：` 与 `＠`）

```lnd
// 规范版本：lnd-1.2 · 键名语言：zh · 范围：家庭

# 家庭与保修记录

＠nota n-washer-warranty
标题：厨房洗衣机保修
到期：2028-06-30

发票保存于 home/invoices/washer.pdf。
＠＠
```

## 为什么选择 `.lnd`？

| 能力 | Word / PDF | JSON / YAML | 自由 Markdown | LANDDY `.lnd` |
|---|---|---|---|---|
| 任意设备可编辑（UTF-8） | 需阅读器 | 是 | 是 | **是** |
| 手动编辑不易写坏 | 是 | 脆弱 | 是 | **是** |
| 内置“已验证/假设”区分 | 否 | 需手工 | 否 | **是** |
| 分享前按角色裁剪隐私块 | 否 | 否 | 否 | **是（`evaporar_en:`）** |
| 加密凭据对 AI 不可见 | 否 | 否 | 否 | **是（`@baul` + `age`）** |
| 原生三语关键字 | 文本 | 仅英文 | 文本 | **ES / EN / ZH 逐字节无损** |

## `lnd-1.2` 核心内容

- **唯一 EBNF 语法**（[spec/EBNF.md](spec/EBNF.md)）与**声明式类型注册表**（[spec/schema-v12.lnd](spec/schema-v12.lnd)），支持增量扩展（`ext: paquidermus/v1, ontologia/v1, forense/v1, seguridad/v1, skills/v1`）。
- **完整规范：** [spec/SPEC.zh-CN.md](spec/SPEC.zh-CN.md) · [spec/SPEC.md](spec/SPEC.md) · [spec/SPEC.es.md](spec/SPEC.es.md)（§1–§21，含 RFC-01..14）。
- **默认安全：** `@baul` 加密块（`age-v1-armor` + `header_hmac_sha256:`）、标题前签名头（`hmac_sha256:` / `ed25519:`）、失败闭合规则（`actor: Agente` 不得自行标记为已验证/已决定）及零 JS 严格 CSP HTML 导出。
- **100% 向后兼容** `lnd-1.1`（及旧别名 `cw-1`）。

> 说明：中文保留字目前为初稿，未来如有修订，旧词条会自动转入 `aliases_legacy`（仅提示 `LND-KEY-003`），不会破坏已有文档。

## 精选示例

| 场景 | 文件 |
|---|---|
| 家庭日常（采购、保修、宠物疫苗、每周菜单） | [examples/es/hogar-rutina-gastos.lnd](examples/es/hogar-rutina-gastos.lnd) |
| 家庭旅行安全视图（`vista_ninos`） | [examples/es/estudio-y-viaje-familiar.lnd](examples/es/estudio-y-viaje-familiar.lnd) |
| 盲式基础设施密钥轮换（`@baul` + Saga + MCP） | [examples/es/rotacion-claves-infra.lnd](examples/es/rotacion-claves-infra.lnd) |
| 带重开条件的加权决策（中文） | [examples/zh-CN/decisions-1-2.lnd](examples/zh-CN/decisions-1-2.lnd) |
| 可复用经验记忆（`@experiencia`） | [examples/zh-CN/memory-1-2.lnd](examples/zh-CN/memory-1-2.lnd) |

## 验证命令

```sh
# 推荐：使用 Go 1.27 的 lnd CLI（paquidermus-core / paquidermus-index，含 Apache-2.0 的 lnd render）
lnd validate --strict examples/zh-CN/hello.lnd
lnd render prompt
lnd emit-plan examples/es/rotacion-claves-infra.lnd
lnd project --perfil vista_ninos examples/es/estudio-y-viaje-familiar.lnd

# 仓库自带的旧版参考脚本（Python 3，无第三方依赖）
python3 tools/lnd_check_v12.py --estricto examples/zh-CN/hello.lnd
python3 tools/pruebas_v12.py
```

## 许可证与联系

[Apache-2.0](LICENSE) · 联系：[info@conocimiento.wiki](mailto:info@conocimiento.wiki)
