from enum import Enum


class InventoryItemType(Enum):
    BOOK = "book"
    DEVICE = "device"
    IO_CABLE = "io_cable"
    EQUIPMENT = "equipment"

    def __str__(self):
        return self.value