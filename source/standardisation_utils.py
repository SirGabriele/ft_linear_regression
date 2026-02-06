import numpy


class StandardScaler:
    def __init__(self, data: numpy.ndarray):
        self.mean: float = float(numpy.mean(data))
        self.std: float = float(numpy.std(data))

    def standardise(self, data):
        return (data - self.mean) / self.std

    def rev_standardise(self, data):
        return data * self.std + self.mean
