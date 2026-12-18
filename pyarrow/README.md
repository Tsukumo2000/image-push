# pyarrow · 内网离线包

| 文件 | 版本 | Python | 平台 | 大小 | sha256 |
|---|---|---|---|---|---|
| pyarrow-26.0.1-cp311-cp311-win_amd64.whl | 26.0.1 | 3.11 | win_amd64 | 27.7 MB | 5f681458e4fb81aefef50d3a8a432fe92f8480a87693616f9d95e95ceac8844c |

来源：PyPI 官方（`pip download pyarrow --only-binary=:all: --no-deps`）。

## 安装（离线）

```bash
pip install pyarrow-26.0.1-cp311-cp311-win_amd64.whl --no-index --no-deps
```

（pyarrow 的运行时依赖：numpy、pandas 等要另装；这个包只带 pyarrow 本体。）

## 校验

```bash
certutil -hashfile pyarrow-26.0.1-cp311-cp311-win_amd64.whl SHA256
# 应为 5f681458e4fb81aefef50d3a8a432fe92f8480a87693616f9d95e95ceac8844c
```
