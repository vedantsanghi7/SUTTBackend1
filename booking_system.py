import csv
import os
from typing import Dict, List

from exceptions import RoomNotFoundError, TimeslotAlreadyBookedError, RoomAlreadyExistsError
from models import Room


class BookingSystem:
    CSV_HEADERS = ["room_no", "building", "capacity", "booked_hours"]

    def __init__(self, csv_path: str = "rooms.csv"):
        self.csv_path = csv_path
        self.rooms: Dict[str, Room] = {}
        self.load_from_csv()

    def load_from_csv(self) -> None:
        if not os.path.exists(self.csv_path):
            return
        with open(self.csv_path, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)
            if not rows:
                return
            if rows[0] and rows[0][0].lower() == "room_no":
                rows = rows[1:]
            for row in rows:
                if not row:
                    continue
                room = Room.from_csv_row(row)
                self.rooms[room.room_no] = room

    def save_to_csv(self) -> None:
        with open(self.csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(self.CSV_HEADERS)
            for room in self.rooms.values():
                writer.writerow(room.to_csv_row())

    def create_room(self, room_no: str, building: str, capacity: int) -> None:
        if room_no in self.rooms:
            raise RoomAlreadyExistsError(f"Room '{room_no}' already exists")
        self.rooms[room_no] = Room(room_no=room_no, building=building, capacity=capacity)

    def book_room(self, room_no: str, hour: int) -> None:
        if room_no not in self.rooms:
            raise RoomNotFoundError(f"Room '{room_no}' not found")
        room = self.rooms[room_no]
        if not room.is_available(hour):
            raise TimeslotAlreadyBookedError(f"Room '{room_no}' is already booked at hour {hour}")
        room.book(hour)

    def view_bookings(self, room_no: str) -> Room:
        if room_no not in self.rooms:
            raise RoomNotFoundError(f"Room '{room_no}' not found")
        return self.rooms[room_no]

    def find_rooms(self, building: str = None, min_capacity: int = None, free_at_hour: int = None) -> List[Room]:
        results = []
        for room in self.rooms.values():
            if building and room.building != building:
                continue
            if min_capacity and room.capacity < min_capacity:
                continue
            if free_at_hour is not None and not room.is_available(free_at_hour):
                continue
            results.append(room)
        return results
