# Dependency Injector

[English](README.md) | [Русский](README.ru.md)

Универсальный механизм установки пакетов для VLMHyperBench. Абстрагирует управление пакетами (`pip`, `uv`, `conda`) внутри Docker-контейнеров.

## Установка

```bash
pip install dependency_injector
```

## Использование

```python
from dependency_injector.injector import DependencyInjector
from task_registry.schemas.run import PackageManagerType

injector = DependencyInjector(PackageManagerType.UV)
cmd = injector.generate_install_command(["numpy", "git+https://github.com/user/repo"])
print(cmd) # uv pip install --system numpy git+https://github.com/user/repo
```
