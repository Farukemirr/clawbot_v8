class CanaryManager:
    ratio = 10

    @classmethod
    def set_ratio(cls, r):
        cls.ratio = r

    @classmethod
    def get_ratio(cls):
        return cls.ratio
