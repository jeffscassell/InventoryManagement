from enum import Enum


class InventoryItemType(Enum):
    BOOK = "Books"
    DEVICE = "Devices"
    IO_CABLE = "IO_Cables"
    EQUIPMENT = "Equipment"

    def __str__(self):
        return self.value