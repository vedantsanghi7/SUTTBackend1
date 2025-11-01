from dataclasses import dataclass, field
from typing import Set, List


@dataclass
class Room:
    room_no: str
    building: str
    capacity: int
    booked_hours: Set[int] = field(default_factory=set)

    def is_available(self, hour: int) -> bool:
        return hour not in self.booked_hours

    def book(self, hour: int) -> None:
        if hour < 0 or hour > 23:
            raise ValueError("Hour must be between 0 and 23")
        self.booked_hours.add(hour)

    def cancel_booking(self, hour: int) -> None:
        self.booked_hours.discard(hour)

    def booked_hours_as_str(self) -> str:
        if not self.booked_hours:
            return ""
        return ";".join(str(h) for h in sorted(self.booked_hours))

    @classmethod
    def from_csv_row(cls, row: List[str]):
        room_no, building, capacity = row[0], row[1], int(row[2])
        booked = set()
        if len(row) > 3 and row[3].strip():
            for part in row[3].split(";"):
                part = part.strip()
                if part:
                    booked.add(int(part))
        return cls(room_no=room_no, building=building, capacity=capacity, booked_hours=booked)

    def to_csv_row(self) -> List[str]:
        return [self.room_no, self.building, str(self.capacity), self.booked_hours_as_str()]
