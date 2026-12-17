"""麦克风检测工具：运行后对着麦克风说话，观察音量变化。"""
from __future__ import annotations

import time

from voice_agent.audio import MicRecorder, dbfs


def main() -> None:
    recorder = MicRecorder()
    print("开始检测麦克风，请说话 5 秒...")
    recorder.start()
    levels = []
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        chunk = recorder.read(timeout=0.2)
        if chunk:
            level = dbfs(chunk)
            levels.append(level)
            print(f"\r当前音量：{level:6.1f} dBFS", end="", flush=True)
    recorder.stop()
    print("\n")
    if not levels:
        print("没有读到音频数据，请检查麦克风权限和默认输入设备。")
        return
    print(f"最低：{min(levels):.1f} dBFS，最高：{max(levels):.1f} dBFS")
    if max(levels) < -50:
        print("音量偏低：请靠近麦克风，或把 ENERGY_THRESHOLD_DB 调低（例如 -55）。")
    else:
        suggested = max(min(max(levels) - 12, -15), -55)
        print(f"建议把 ENERGY_THRESHOLD_DB 设为约 {suggested:.1f}")


if __name__ == "__main__":
    main()
