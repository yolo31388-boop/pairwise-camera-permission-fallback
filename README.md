# pairwise-camera-permission-fallback

## 领域

应用开发

## 主题

相机权限拒绝与降级

## 说明

拒绝按说明引导、降级按相册通道、初始化按权限前置。

## 目录

- `mobile/__init__.py`
- `mobile/camperm.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_camperm.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
