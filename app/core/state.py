class State:
    # Sistem bilgileri
    version = "v8"
    env = "design"  # design | staging | production
    status = "running"  # running | paused | stopped

    # Canary
    canary_ratio = 10

    # Merge kontrolü
    merge_enabled = False

    # Recursive kontrol
    recursion_depth = 0
    max_recursion_depth = 2

    # Latency
    last_latency = 0.0

    # Kill switch
    kill_switch = False

    # --- SYSTEM COMMAND METHODS ---

    @classmethod
    def set_env(cls, value: str):
        cls.env = value

    @classmethod
    def get_env(cls):
        return cls.env

    @classmethod
    def set_status(cls, value: str):
        cls.status = value

    @classmethod
    def get_status(cls):
        return cls.status

    @classmethod
    def enable_merge(cls):
        cls.merge_enabled = True

    @classmethod
    def disable_merge(cls):
        cls.merge_enabled = False

    @classmethod
    def is_merge_enabled(cls):
        return cls.merge_enabled

    @classmethod
    def set_canary_ratio(cls, value: int):
        cls.canary_ratio = value

    @classmethod
    def get_canary_ratio(cls):
        return cls.canary_ratio

    @classmethod
    def increment_recursion(cls):
        cls.recursion_depth += 1

    @classmethod
    def reset_recursion(cls):
        cls.recursion_depth = 0

    @classmethod
    def can_recurse(cls):
        return cls.recursion_depth < cls.max_recursion_depth

    @classmethod
    def update_latency(cls, value: float):
        cls.last_latency = value

    @classmethod
    def get_latency(cls):
        return cls.last_latency

    @classmethod
    def activate_kill_switch(cls):
        cls.kill_switch = True

    @classmethod
    def deactivate_kill_switch(cls):
        cls.kill_switch = False

    @classmethod
    def is_killed(cls):
        return cls.kill_switch

    @classmethod
    def system_info(cls):
        return {
            "version": cls.version,
            "env": cls.env,
            "status": cls.status,
            "canary_ratio": cls.canary_ratio,
            "merge_enabled": cls.merge_enabled,
            "recursion_depth": cls.recursion_depth,
            "latency": cls.last_latency,
            "kill_switch": cls.kill_switch,
        }
