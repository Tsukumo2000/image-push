# pyarrow · 内网离线包

| 文件 | 版本 | Python | 平台 | 大小 | sha256 |
|---|---|---|---|---|---|
| pyarrow-26.0.1-cp311-cp311-win_amd64.whl | 26.0.1 | 3.11 | win_amd64 | 27.7 MB | 5f681458e4fb81aefef50d3a8a432fe92f8480a87693616f9d95e95ceac8844c |
| pyarrow-26.0.1-cp312-cp312-win_amd64.whl | 26.0.1 | 3.12 | win_amd64 | 27.7 MB | 9379f0d1056cad6866c4697aec83a15830202ec7e0bd52f8bd508b316260fa61 |

来源：PyPI 官方（`pip download pyarrow --only-binary=:all: --no-deps`）。

## 安装（离线）

```bash
pip install pyarrow-26.0.1-cp311-cp311-win_amd64.whl --no-index --no-deps   # Python 3.11
pip install pyarrow-26.0.1-cp312-cp312-win_amd64.whl --no-index --no-deps   # Python 3.12
```

（pyarrow 的运行时依赖：numpy、pandas 等要另装；这两个包只带 pyarrow 本体。）

## 校验

```bash
certutil -hashfile pyarrow-26.0.1-cp311-cp311-win_amd64.whl SHA256
# 应为 5f681458e4fb81aefef50d3a8a432fe92f8480a87693616f9d95e95ceac8844c
certutil -hashfile pyarrow-26.0.1-cp312-cp312-win_amd64.whl SHA256
# 应为 9379f0d1056cad6866c4697aec83a15830202ec7e0bd52f8bd508b316260fa61
