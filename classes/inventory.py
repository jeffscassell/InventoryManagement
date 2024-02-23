from abc import ABC, abstractmethod

class Inventory:
    """ An abstract base class for inventory objects. """

    inventoryId: int
    locationId: int
    projectId: int
    pictureId: list[int]

    def __init__(
            self,
            inventoryId: int,
            locationId: int,
            projectId: int = None,
            pictureId: list[int] = None
        ) -> None:

        self.inventoryId = inventoryId
        self.locationId = locationId
        self.projectId = projectId
        self.pictureId = pictureId