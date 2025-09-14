from dataclasses import dataclass

@dataclass
class DriverResults:
    raceId: int
    position: int
    points: int

    def __hash__(self):
        return hash(self.raceId)