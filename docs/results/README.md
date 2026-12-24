# 本地环境与自测记录

## 环境

| 项 | 版本 / 说明 |
| --- | --- |
| 操作系统 | Windows x64 |
| Node.js | v20.20.2 |
| npm | 10.8.2 |
| VS Code 测试版本 | 1.151.1（`@vscode/test-electron` 自动下载） |

## 执行命令与结果

### 1. 依赖安装

```shell
npm install
```

### 2. 静态检查（lint）

```shell
npm run lint
```

结果：退出码 0，0 error / 0 warning。完整输出见 `lint.txt`。

### 3. 单元测试

```shell
npm test
```

结果：退出码 0，`1 passing`（Sample test）。完整输出见 `test.txt`。

> 说明：测试日志中出现的 MCP 列表 `-32603` 报错来自临时测试用 VS Code 环境（policy-context-unavailable），与本扩展代码无关，不影响测试结论。

## 扩展功能实测（扩展宿主窗口）

在 `code --extensionDevelopmentPath=<工程>` 启动的扩展宿主窗口中，以 `examples/demo.py` 为演示脚本实测三项语言能力：

| 功能 | 触发方式 | 截图 |
| --- | --- | --- |
| 方法 / 属性补全 | 对象名后输入英文点号 | `../../images/completion-method.png` |
| 签名帮助 | 方法名后输入左括号 | `../../images/signature-help.png` |
| 悬停文档 | 光标停在类名 / 方法名上 | `../../images/hover-doc.png` |

## 结果文件

- `env.txt`：Node / npm 版本
- `lint.txt`：lint 完整输出
- `test.txt`：测试完整输出
- `make_screenshot.py`：将上述输出渲染为结果截图的脚本（可选，便于复现）
- 自测结果截图：`../../images/selftest-result.png`（lint 0 告警、测试 1 passing）
- 功能实测截图：`completion-method.png` / `signature-help.png` / `hover-doc.png`（见上表）
- 演示脚本：`../../examples/demo.py`
