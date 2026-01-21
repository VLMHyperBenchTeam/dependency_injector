import unittest
import sys
import os

# Add paths to sys.path for testing
sys.path.append(os.path.abspath("packages/dependency_injector/src"))
sys.path.append(os.path.abspath("packages/task-registry/src"))

from dependency_injector.injector import DependencyInjector
from task_registry.schemas.run import PackageManagerType
from task_registry.schemas.base import GitSource, PyPISource, LocalSource

class TestDependencyInjector(unittest.TestCase):
    def test_pip_install(self):
        injector = DependencyInjector(PackageManagerType.PIP)
        cmd = injector.generate_install_command(["numpy", "pandas"])
        self.assertEqual(cmd, "python -m pip install numpy pandas")

    def test_uv_install(self):
        injector = DependencyInjector(PackageManagerType.UV)
        cmd = injector.generate_install_command(["numpy"])
        self.assertEqual(cmd, "uv pip install --system numpy")

    def test_git_source(self):
        injector = DependencyInjector(PackageManagerType.PIP)
        source = GitSource(url="https://github.com/user/repo", ref="v1.0")
        cmd = injector.generate_install_command([source])
        self.assertEqual(cmd, "python -m pip install git+https://github.com/user/repo@v1.0")

    def test_inject_into_command(self):
        injector = DependencyInjector(PackageManagerType.PIP)
        full_cmd = injector.inject_into_command("python run.py", ["numpy"])
        self.assertEqual(full_cmd, "python -m pip install numpy && python run.py")

if __name__ == "__main__":
    unittest.main()