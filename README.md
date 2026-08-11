# 样本驱动型设计

> 把参考变成方法，不把方法变成模板。

`sample-driven-design` 是一个面向 Codex 的中文设计 Skill。它从样本中提取结构、节奏和解决问题的方式，再根据当前内容重新处理语言、字体、布局、素材与动效。

## 安装

在 Windows PowerShell 中运行：

```powershell
git clone https://github.com/liq7993/sample-driven-design.git "$env:USERPROFILE\.codex\skills\sample-driven-design"
```

重新启动 Codex，然后使用 `$sample-driven-design`。

## 第一次使用

```text
使用 $sample-driven-design 做一个黄色的 Apple 类产品首页。
保留聚焦与叙事能力，不复制 Apple 的配色、字体、素材和页面顺序。
```

Skill 会先明确需求和禁区，再选择适合当前任务的样本。样本提供方法，不提供现成主题；临时分析的网站也不会自动变成永久偏好。

## 适用范围

- 网站、应用与对话界面
- 简体中文改写、字体选择、断行与语义强调
- 漫画文字、插画题字、署名与水印
- GitHub README、设计说明与结构化设计蓝图
- 成品中的乱码、占位符、原始 JSON、调试信息和重复解释

## 更多用法

```text
使用 $sample-driven-design 重新处理这个中文标题，
检查真实字体、标点、对齐、语义强调和手机端换行。
```

```text
使用 $sample-driven-design 临时分析三星官网，
只提取适合当前项目的方法，不写入永久样本。
```

```text
使用 $sample-driven-design 重写这个开源项目的中文 README，
先判断它是入口、快速开始、开发指南还是内容目录。
```

## 校验

```powershell
python scripts\design_os.py --validate
python scripts\design_os.py --self-test
python scripts\validate_blueprint.py --self-test
```

## 参与

改进可以通过 Pull Request 提交。一般问题的公开反馈渠道尚未开放。

## 许可

[MIT License](LICENSE) © 2026 liq7993
