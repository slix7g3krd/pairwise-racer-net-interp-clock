# pairwise-racer-net-interp-clock

## 领域

游戏、图形与多媒体

## 主题

赛车网络插值与计时判定

## 说明

固定 tick 插值、碰撞特效回滚、检查点幂等序号。

初始状态下 `game/racer.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
