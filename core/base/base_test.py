import pytest
from typing import Dict, Any
from core.base.driver_factory import DriverAdapter
from core.utils.logger import log

@pytest.mark.usefixtures("init_driver")
class BaseTest:
    """
    Base Test class.
    All test classes should inherit from this to automatically inject the
    initialized driver, environment configurations, and setup hooks.
    """
    driver: DriverAdapter
    env_config: Dict[str, Any]
    global_config: Dict[str, Any]

    @pytest.fixture(autouse=True)
    def setup_base(self, init_driver, get_env_config, get_global_config):
        """
        Ties pytest fixtures directly to class fields for simple reference in test cases.
        """
        self.driver = init_driver
        self.env_config = get_env_config
        self.global_config = get_global_config
        log.info(f"Initialized test: {self.__class__.__name__}")
        yield
        log.info(f"Completed test: {self.__class__.__name__}")
