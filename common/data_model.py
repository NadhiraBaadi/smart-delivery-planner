from dataclasses import dataclass

@dataclass
class Customer:
    id: int
    x: float
    y: float
    address: str
    open: float          # start of the delivery time window (minutes after 8:00)
    close: float         # end of the delivery time window
    weight: float        # parcel weight (kg)
    value: float         # parcel value / priority

@dataclass
class Depot:
    id: int
    x: float
    y: float

@dataclass
class Vehicle:
    id: int
    capacity: float      # kg
    max_hours: float     # maximum working hours

@dataclass
class RoadEdge:
    u: int               # node index (0 = depot, 1..n = customers)
    v: int
    mean: float          # mean travel time (minutes)
    std: float           # standard deviation of travel time (Module F)
