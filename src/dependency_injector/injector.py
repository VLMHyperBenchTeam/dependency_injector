import logging
from typing import List, Union, Optional
from task_registry.schemas.base import DependencySource, LocalSource, GitSource, PyPISource
from task_registry.schemas.run import PackageManagerType

logger = logging.getLogger(__name__)

class DependencyInjector:
    """
    Handles generation of installation commands for different package managers
    and dependency sources within Docker containers.
    """

    def __init__(self, manager_type: PackageManagerType = PackageManagerType.PIP):
        """
        Initializes the injector with a specific package manager.
        
        Args:
            manager_type: The type of package manager to use (pip, uv, conda).
        """
        self.manager_type = manager_type

    def generate_install_command(self, packages: List[Union[str, DependencySource]]) -> Optional[str]:
        """
        Generates a shell command to install the provided packages.
        
        Args:
            packages: A list of package names (strings) or DependencySource objects.
            
        Returns:
            A string containing the shell command, or None if no packages are provided.
        """
        if not packages:
            return None

        install_targets = []
        for pkg in packages:
            if isinstance(pkg, str):
                install_targets.append(pkg)
            elif isinstance(pkg, PyPISource):
                target = pkg.name
                if pkg.version:
                    target += f"=={pkg.version}"
                install_targets.append(target)
            elif isinstance(pkg, GitSource):
                target = f"git+{pkg.url}"
                if pkg.ref:
                    target += f"@{pkg.ref}"
                install_targets.append(target)
            elif isinstance(pkg, LocalSource):
                # Local sources are expected to be mounted into the container
                target = pkg.path
                if pkg.editable:
                    install_targets.append(f"-e {target}")
                else:
                    install_targets.append(target)

        if not install_targets:
            return None

        targets_str = " ".join(install_targets)
        
        if self.manager_type == PackageManagerType.UV:
            return f"uv pip install --system {targets_str}"
        elif self.manager_type == PackageManagerType.CONDA:
            return f"conda install -y {targets_str}"
        else:  # Default to PIP
            return f"python -m pip install {targets_str}"

    def inject_into_command(self, base_command: str, packages: List[Union[str, DependencySource]]) -> str:
        """
        Prepends the installation command to a base command.
        
        Args:
            base_command: The command to execute after installation.
            packages: List of packages to install.
            
        Returns:
            The combined command string.
        """
        install_cmd = self.generate_install_command(packages)
        if install_cmd:
            return f"{install_cmd} && {base_command}"
        return base_command