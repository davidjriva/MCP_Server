from typing import TypedDict, List

class TimeFrame(TypedDict):
    time: str
    isAvailable: bool

class Day(TypedDict):
    date: str
    timeFrames: List[TimeFrame]

class AppointmentsResponse(TypedDict):
    days: List[Day]
