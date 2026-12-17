清华源镜像下载
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
# 本地语音智能体

一个运行在 Windows 电脑上的语音助手：语音唤醒 → 听你说话 → 调用大模型 → 语音回复，支持连续对话。

## 功能

- **语音唤醒**：默认唤醒词「小助手」「你好小智」，可在 `.env` 里改
- **语音识别**：支持 Google 免费接口 / OpenAI 兼容 Whisper / 本地 faster-whisper
- **大模型对话**：兼容 OpenAI、DeepSeek、通义千问兼容模式、Moonshot 等 `chat/completions` 接口
- **语音回复**：默认 edge-tts 中文自然音色，可切换 Windows 自带离线语音
- **连续对话**：唤醒后连续聊天，30 秒无人说话自动回到待机；说「退出」结束
- **本地运行**：麦克风采集、端点检测、播报都在本机完成，只有识别和模型调用走网络（除非用本地识别）

## 快速开始

1. 双击运行 `安装依赖.bat`（会创建 `.venv` 并安装依赖；首次需下载约几十 MB，请耐心等待）
2. 把 `.env.example` 复制一份，重命名为 `.env`
3. 在 `.env` 中填写你的大模型 API Key，并按需要改 `LLM_BASE_URL`、`LLM_MODEL`
4. 双击 `启动语音助手.bat`
5. 对着麦克风说「小助手，今天天气怎么样？」

> 第一次启动会检测环境噪声约 1 秒，请保持安静。

## 配置示例

以 DeepSeek 为例，`.env` 中这样填：

```ini
LLM_API_KEY=你的APIKey
LLM_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
```

通义千问兼容模式：

```ini
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL=qwen-plus
```

## 识别引擎怎么选

| ASR_ENGINE | 优点 | 注意 |
| --- | --- | --- |
| `google` | 免配置、免 Key | 依赖网络，部分地区可能不稳定 |
| `openai` | 准确率较高 | 需要接口同时支持 `/audio/transcriptions` |
| `local` | 完全离线、隐私最好 | 需先执行 `pip install faster-whisper`，首次运行会下载模型 |

国内网络建议优先试 `local`，或换成你自己的 OpenAI 兼容 Whisper 服务。

## 常用调整

- **唤醒词**：`WAKE_WORDS=小助手,你好小智,hey assistant`
- **听不清 / 老是误触发**：先双击 `检测麦克风.bat` 看音量，再调 `ENERGY_THRESHOLD_DB`（调低更灵敏，调高更保守）
- **说完就截断**：把 `SILENCE_MS` 调大，例如 `1200`
- **回复太长**：把 `MAX_REPLY_CHARS` 调小，或改 `SYSTEM_PROMPT` 要求更简洁
- **不用语音播报**：`TTS_ENGINE=none`，只看屏幕文字
- **离线播报**：`TTS_ENGINE=sapi`（使用 Windows 自带语音，中文音色取决于系统已安装的语音包）

## 目录结构

```
main.py                 程序入口
check_mic.py            麦克风音量检测
voice_agent/
  agent.py              唤醒与对话主流程
  audio.py              麦克风采集与 VAD
  asr.py                语音识别后端
  llm.py                大模型接口调用
  tts.py                语音合成
  config.py             配置加载
.env.example            配置模板
requirements.txt        依赖
安装依赖.bat / 启动语音助手.bat / 检测麦克风.bat
```

## 常见问题

- **双击「安装依赖.bat」没反应**：请确认该文件不是 0 字节（正常应有几百字节）。脚本已改为优先使用 Windows 的 `py -3`，可绕过 Microsoft Store 的 `python` 占位程序。
- **提示找不到麦克风**：检查 Windows 设置 → 隐私和安全性 → 麦克风，允许桌面应用访问；确认默认输入设备正常。
- **提示 API 返回 401/403**：检查 API Key 是否正确、余额是否充足、`LLM_BASE_URL` 是否写对。
- **一直听不到唤醒**：运行 `检测麦克风.bat`，把 `ENERGY_THRESHOLD_DB` 调到说话时最高音量以下 10 dB 左右。
- **助手自己的声音被当成用户说话**：程序已在播报时暂停录音；若仍出现，把 `SILENCE_MS` 调大。
