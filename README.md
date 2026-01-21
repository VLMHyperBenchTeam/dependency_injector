# Dependency Injector

[English](README.md) | [Русский](README.ru.md)

Universal package installation mechanism for VLMHyperBench. It abstracts package management (`pip`, `uv`, `conda`) inside Docker containers.

## Installation

```bash
pip install dependency_injector
```

## Usage

```python
from dependency_injector.injector import DependencyInjector
from task_registry.schemas.run import PackageManagerType

injector = DependencyInjector(PackageManagerType.UV)
cmd = injector.generate_install_command(["numpy", "git+https://github.com/user/repo"])
print(cmd) # uv pip install --system numpy git+https://github.com/user/repo
```
