import React, { useMemo } from 'react'
import { useNavigate, useSearchParams } from "react-router-dom"

import { AgGridReact } from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import {
    GridApi,
    PaginationChangedEvent,
    RowClassParams,
    RowClickedEvent,
    ValueGetterParams
} from 'ag-grid-community'

import {
    BookGroup,
    DeviceGroup,
    EquipmentGroup,
    IO_CableGroup,
    sampleInventoryItems,
    sampleInventoryItemGroups
} from '../sampleItems'
import { Book, Equipment, IO_Cable, Device } from '../sampleItems'



interface InventoryItemGroups {
    books: BookGroup[] | null,
    cables: IO_CableGroup[] | null,
    equipment: EquipmentGroup[] | null,
    devices: DeviceGroup[] | null
}

interface DefaultRow {
    availability: string,
    name: string,
    itemType: string
}

interface BookRow {
    id: string,
    availability: string,
    title: string,
    authors: string,
    edition: string,
    year: string,
    pageCount: string
}

interface DeviceRow {
    id: string,
    availability: string,
    name: string,
    type: string,
    manufacturer: string,
    model: string,
    version: string
}

interface EquipmentRow {
    id: string,
    availability: string,
    name: string,
    type: string,
    manufacturer: string
}

interface CableRow {
    id: string,
    availability: string,
    type: string,
    length: string,
    usbConnectorA: string,
    usbConnectorB: string,
    outputVolts: string,
    outputMilliamps: string
}

const ItemType = {
    BOOK: "Books",
    DEVICE: "Devices",
    EQUIPMENT: "Equipment",
    CABLE: "Cables"
}

export default function Inventory() {

    // TODO allow filtering based on any of the data in the table
    // searching for a serial will show the associated group

    // should any filters persist between page loads? if so, store variables in session storage rather than params
    // page variable can be in params, don't care if that persists between page loads
    // TODO allow filtering based on item sub-types, like device type, equipment type, etc.
    // TODO display all current filters individually (each is displayed as a tiny card, or something)
    // TODO allow clearing individual filters (selected item group, item type, ...). there's an x you can click in the button?
    // example UI element: (Linux Basics for Hackers x) (Books x)



    /*

    1. fetch all the inventory group data (one giant monolith structure)
        reason: can be cached pretty easily, since it's only a single (albeit large) piece of data.
        will be slow to load the first time (maybe), but every subsequent call from any user will be instant until the database
        changes, and the cache needs to be rebuilt/modified

        data: {
            books: [],
            equipment: [],
            cables: [],
            devices: []
        }
        
    2. default columns: name, item type, quantity

    3. filtering

        start filtering narrow and end wide
        stop filtering on first match

        -- match: single item group; can only be 1
        user selects a group
            change columns based on item type
            filter that group's data instead of the inventory groups
        
        -- match: group type (item type); can only be 1
        user selects an item type to filter by
            change columns based on item type
            TODO change filter sub-options based on item type (e.g., author/ISBN for books, features/manufacturer for devices)
            filter only that item type's groups instead of all inventory groups

        -- default match: no filters, all groups
        default
            filter all inventory groups based on search bar's query
            use default columns
        
    */

    const [searchParameters, setSearchParameters] = useSearchParams()
    const navigate = useNavigate()
    const gridReference = React.useRef<GridApi>()

    // search filters
    const currentPage = Number(searchParameters.get("page")) || 0
    const selectedGroupFilter = searchParameters.get("group") || ""
    const itemTypeFilter = searchParameters.get("itemType") || ""
    const searchFilter = searchParameters.get("search") || ""

    // different table columns for different filter criteria
    const defaultColumns = useMemo(() => ([
        { field: "id", hide: true },
        { field: "availability", flex: 1 },
        { field: "name", flex: 3 },
        { field: "itemType", flex: 1 }
    ]), [])
    const bookColumns = useMemo(() => [
        { field: "bookId", hide: true },
        { field: "availability", flex: 1 },
        { field: "title", flex: 3 },
        { field: "authors", flex: 2 },
        { field: "edition", flex: 1 },
        { field: "year", flex: 1 },
        { field: "pageCount", flex: 1 }
    ], [])
    const deviceColumns = useMemo(() => [
        { field: "deviceId", hide: true },
        { field: "availability", flex: 1 },
        { field: "name", flex: 3 },
        { field: "manufacturer", flex: 2 },
        { field: "type", flex: 1 },
        { field: "model", flex: 1 },
        { field: "version", flex: 1 }
    ], [])
    const equipmentColumns = useMemo(() => [
        { field: "deviceId", hide: true },
        { field: "availability", flex: 1 },
        { field: "name", flex: 3 },
        { field: "manufacturer", flex: 2 },
        { field: "type", flex: 1 }
    ], [])
    const cableColumns = useMemo(() => [
        { field: "cableId", hide: true },
        { field: "availability", flex: 1 },
        { field: "type", flex: 2 },
        {
            headerName: "Length",
            flex: 1,
            valueGetter: (params: ValueGetterParams<CableRow>) => {
                // format length from inches into feet and inches, e.g., 18 inches to 1'6"
                if (params.data)
                    return `${Math.floor(Number(params.data.length) / 12)}'${Number(params.data.length) % 12}"`
            }
        },
        { field: "usbConnectorA", headerName: "USB (A)", flex: 1 },
        { field: "usbConnectorB", headerName: "USB (B)", flex: 1 },
        { field: "outputVolts", headerName: "Volts", flex: 1 },
        { field: "outputMilliamps", headerName: "Milliamps", flex: 1 }
    ], [])

    // styling rules for table rows
    const rowClassRules = useMemo(() => ({
        "red-row": (params: RowClassParams) => 
            Number.parseFloat(params.data.availability) === 0 || params.data.availability === "No"
    }), [])

    // items queried from the database
    const [inventoryItemGroups, setInventoryGroups] = React.useState<InventoryItemGroups>()
    const [inventoryItems, setInventoryItems] = React.useState<Book[] | Device[] | Equipment[] | IO_Cable[]>([])

    // display the chosen filters so they can be cleared with buttons
    const [itemTypeFilterButton, setItemTypeFilterButton] = React.useState("")
    const [itemGroupFilterButton, setItemGroupFilterButton] = React.useState("")

    // table data
    const [selectedColumns, setSelectedColumns] = React.useState<Object[]>([])
    const [rowData, setRowData] = React.useState<Object[]>([])



    React.useEffect(() => {
        // TODO fetch inventory groups data from API
        setInventoryGroups(sampleInventoryItemGroups)
    }, [])

    // keep table updated when inventory or any search options change
    React.useEffect(() => {
        setRowData(getFilteredRows())
    }, [inventoryItemGroups, inventoryItems, searchFilter, itemTypeFilter, selectedGroupFilter])



    function restoreTableState() {
        // set the table's page if user is navigating back from somewhere else
        // and only if it was on a different page than starting
        if (gridReference.current) {
            if (currentPage !== 0)
                gridReference.current.paginationGoToPage(currentPage)
        }
    }

    function filterByItemType(itemType?: string) {
        if (!itemType || itemType === itemTypeFilter) {
            setSearchParameters(oldParams => {
                oldParams.delete("itemType")
                return oldParams
            })
            setItemTypeFilterButton("")
        } else {
            setSearchParameters(oldParams => {
                oldParams.set("itemType", itemType)
                return oldParams
            })
            setItemTypeFilterButton(itemType)
        }
    }

    async function fetchItems(itemType: string, itemId: string) {
        let items: Book[] | Device[] | Equipment[] | IO_Cable[] = []

        //TODO fetch all items matching ID from API
        switch (itemType) {
            case ItemType.BOOK:
                items = sampleInventoryItems.books
                break
            case ItemType.DEVICE:
                items = sampleInventoryItems.devices
                break
            case ItemType.EQUIPMENT:
                items = sampleInventoryItems.equipment
                break
            case ItemType.CABLE:
                items = sampleInventoryItems.cables
                break
        }

        setInventoryItems(items)
    }

    function filterByItemGroup(itemType?: string, itemId?: string) {
        if (!inventoryItemGroups)
            throw Error

        if (itemType && itemId) {
            setSearchParameters(oldParams => {
                oldParams.set("group", `${itemType}-${itemId}`)
                return oldParams
            })

            switch (itemType) {
                case ItemType.BOOK:
                    if (!inventoryItemGroups?.books)
                        throw Error
                    const book: BookGroup | undefined = inventoryItemGroups?.books.find(bookGroup =>
                        bookGroup.bookId === itemId)
                    if (book) {
                        setItemGroupFilterButton(book.title)
                        fetchItems(ItemType.BOOK, book.bookId)
                    }
                    break
                case ItemType.DEVICE:
                    if (!inventoryItemGroups?.devices)
                        throw Error
                    const device: DeviceGroup | undefined = inventoryItemGroups?.devices.find(deviceGroup =>
                        deviceGroup.deviceId === itemId)
                    if (device) {
                        setItemGroupFilterButton(device.name)
                        fetchItems(ItemType.DEVICE, device.deviceId)
                    }
                    break
                case ItemType.EQUIPMENT:
                    if (!inventoryItemGroups?.equipment)
                        throw Error
                    const equipment: EquipmentGroup | undefined = inventoryItemGroups?.equipment.find(equipmentGroup =>
                        equipmentGroup.equipmentId === itemId)
                    if (equipment) {
                        setItemGroupFilterButton(equipment.name)
                        fetchItems(ItemType.EQUIPMENT, equipment.equipmentId)
                    }
                    break
                case ItemType.CABLE:
                    if (!inventoryItemGroups?.cables)
                        throw Error
                    const cable: IO_CableGroup | undefined = inventoryItemGroups?.cables.find(cableGroup =>
                        cableGroup.cableId === itemId)
                    if (cable) {
                        setItemGroupFilterButton(cable.type)
                        fetchItems(ItemType.CABLE, cable.cableId)
                    }
                    break
            }
        } else {
            setSearchParameters(oldParams => {
                oldParams.delete("group")
                return oldParams
            })

            setItemGroupFilterButton("")
        }
    }

    function clearAllFilters() {
        filterByItemGroup()
        filterByItemType()
    }

    function handleSearchChange(event: React.ChangeEvent<HTMLInputElement>) {
        const value = event.target.value

        setSearchParameters(oldParams => {
            oldParams.set("search", value)
            return oldParams
        })
    }

    function handlePageChange(event: PaginationChangedEvent) {
        // only update the search parameter when the page is actually changed
        // (not during rendering process)
        if (gridReference.current && event.newPage) {
            setSearchParameters(oldParams => {
                oldParams.set("page", String(gridReference.current?.paginationGetCurrentPage()))
                return oldParams
            })
        }
    }

    function handleRowClick(event: RowClickedEvent) {
        const itemType = event.data.itemType || itemTypeFilter

        // let itemType, id = ""
        // if ("id" in row) {
        //     itemType = row.itemType
        //     id = row.id
        // } else if ("bookId" in row) {
        //     itemType = ItemType.BOOK
        //     id = row.bookId
        // } else if ("deviceId" in row) {
        //     itemType = ItemType.DEVICE
        //     id = row.deviceId
        // } else if ("equipment" in row) {
        //     itemType = ItemType.EQUIPMENT
        //     id = row.equipmentId
        // } else if ("cableId" in row) {
        //     itemType = ItemType.CABLE
        //     id = row.cableId
        // }

        // if clicking a group, set group filter
        if (!selectedGroupFilter) {
            filterByItemGroup(itemType, event.data.id)
        }

        // if clicking a singular item, navigate to item page via serial
        if (selectedGroupFilter) {
            navigate(`/item/${event.data.inventorySerial}`)
        }
    }

    // query the database again for groups data (in case its become outdated, such as new items added, checked out, etc.)
    //! if performance is an issue, implement this as a button; otherwise, it happens every time the page loads
    function refreshDatabase() {
        // fetch inventory groups data from API
    }

    function getFilteredRows() {

        //! could un-nest this function for optimization if needed
        function objectContainsSearchValue(object: Object): boolean {
            // somewhere this function is getting called with an empty object on occasion
            if (!object)
                return false

            // iterate through the object's values in the key/value pairs
            return Object.values(object).some(value => {
                if (typeof value === "string")
                    return value.toLowerCase().includes(searchFilter.toLowerCase())

                // recurse if the value is another object (really it's an array...)
                else if (typeof value === "object")
                    return objectContainsSearchValue(value)
            })
        }

        function getMatchedObjects(objects: Object[]) {
            return objects.filter(object => objectContainsSearchValue(object))
        }

        type ItemType = Book | Device | Equipment | IO_Cable; // Define your specific types
        type ItemGroupType = BookGroup | DeviceGroup | EquipmentGroup | IO_CableGroup; // Define your specific types

        function getMatchedRows(itemData: ItemGroupType[] | ItemType[]) {
            return itemData.map(item => {
                let availability = "ERROR"; // Default availability message
                let authors = "ERROR"; // Initialize authors with a default value

                // Check if the item is of type ItemType
                if ("isAvailable" in item) {
                    availability = item.isAvailable ? "Yes" : "No";
                }
                // Check if the item is of type ItemGroupType
                else if ("numAvailable" in item && "numTotal" in item) {
                    availability = `${item.numAvailable}/${item.numTotal}`; // Correctly using template literals
                }

                // Check if authors exist in the item
                if ("authors" in item) {
                    authors = item.authors[0]; // Start with the first author

                    // Handle multiple authors if they exist
                    if (item.authors.length > 1) {
                        authors = item.authors.slice(1).reduce((acc, author) =>
                            `${acc}, ${author}`, authors); // Concatenate remaining authors
                    }
                }

                let id = "ERROR"
                if ("bookId" in item) {
                    id = item.bookId
                } else if ("deviceId" in item) {
                    id = item.deviceId
                } else if ("equipmentId" in item) {
                    id = item.equipmentId
                } else if ("cableId" in item){
                    id = item.cableId
                }

                const modifiedKeys = [
                    "isAvailable",
                    "numAvailable",
                    "numTotal",
                    "authors",
                    "bookId",
                    "deviceId",
                    "equipmentId",
                    "cableId",
                ]
                return {
                    id,
                    availability,
                    authors,
                    ...Object.fromEntries(Object.keys(item).map(key => 
                        (key !in modifiedKeys)
                            ? [key, item[key as keyof typeof item]]
                            : [] // Exclude authors as it's already added
                    ))
                };
            });
        }

        function getMatchedBookRows(books: BookGroup[] | Book[]) {
            return books.map(book => {
                let availability = "ERROR"
                if ("isAvailable" in book)
                    availability = book.isAvailable ? "Yes" : "No"
                else if ("numAvailable" in book && "numTotal" in book)
                    availability = `${book.numAvailable}/${book.numTotal}`

                let authors = book.authors[0]
                if (book.authors.length > 1)
                    book.authors.forEach((author, index) => {
                        if (index === 0)
                            return
                        authors = `${authors}, ${author}`
                    })

                return {
                    id: book.bookId,
                    availability,
                    title: book.title,
                    authors,
                    edition: book.edition || "",
                    year: book.year || "",
                    pageCount: book.pageCount || ""
                }
            })
        }

        function getMatchedDeviceRows(devices: DeviceGroup[] | Device[]) {
            return devices.map(device => {
                let availability = "ERROR"
                if ("isAvailable" in device)
                    availability = device.isAvailable ? "Yes" : "No"
                else if ("numAvailable" in device && "numTotal" in device)
                    availability = `${device.numAvailable}/${device.numTotal}`

                return {
                    id: device.deviceId,
                    availability,
                    name: device.name,
                    type: device.type,
                    manufacturer: device.manufacturer,
                    model: device.model || "",
                    version: device.version || ""
                }
            })
        }

        function getMatchedEquipmentRows(equipment: EquipmentGroup[] | Equipment[]) {
            return equipment.map(singleEquipment => {
                let availability = "ERROR"
                if ("isAvailable" in singleEquipment)
                    availability = singleEquipment.isAvailable ? "Yes" : "No"
                else if ("numAvailable" in singleEquipment && "numTotal" in singleEquipment)
                    availability = `${singleEquipment.numAvailable}/${singleEquipment.numTotal}`

                return {
                    id: singleEquipment.equipmentId,
                    availability,
                    name: singleEquipment.name,
                    manufacturer: singleEquipment.manufacturer,
                    type: singleEquipment.type
                }
            })
        }
        function getMatchedCableRows(cables: IO_CableGroup[] | IO_Cable[]) {
            return cables.map(cable => {
                let availability = "ERROR"
                if ("isAvailable" in cable)
                    availability = cable.isAvailable ? "Yes" : "No"
                else if ("numAvailable" in cable && "numTotal" in cable)
                    availability = `${cable.numAvailable}/${cable.numTotal}`

                return {
                    id: cable.cableId,
                    availability,
                    type: cable.type,
                    length: cable.length,
                    usbConnectorA: cable.usbConnectorA || "",
                    usbConnectorB: cable.usbConnectorB || "",
                    outputVolts: cable.outputVolts || "",
                    outputMilliamps: cable.outputMilliamps || ""
                }
            })
        }

        const emptyRowData: Object[] = []

        if (!inventoryItemGroups)
            return emptyRowData

        if (selectedGroupFilter) {
            if (inventoryItems.length === 0)
                return emptyRowData

            if ("bookId" in inventoryItems[0]) {
                const matchedBooks = getMatchedObjects(inventoryItems) as Book[]
                const matchedRows: BookRow[] = getMatchedBookRows(matchedBooks)
                setSelectedColumns(bookColumns)
                return matchedRows || emptyRowData
            } else if ("deviceId" in inventoryItems[0]) {
                const matchedDevices = getMatchedObjects(inventoryItems) as Device[]
                const matchedRows: DeviceRow[] = getMatchedDeviceRows(matchedDevices)
                setSelectedColumns(deviceColumns)
                return matchedRows || emptyRowData
            } else if ("equipmentId" in inventoryItems[0]) {
                const matchedEquipment = getMatchedObjects(inventoryItems) as Equipment[]
                const matchedRows: EquipmentRow[] = getMatchedEquipmentRows(matchedEquipment)
                setSelectedColumns(equipmentColumns)
                return matchedRows || emptyRowData
            } else if ("cableId" in inventoryItems[0]) {
                const matchedCables = getMatchedObjects(inventoryItems) as IO_Cable[]
                const matchedRows: CableRow[] = getMatchedCableRows(matchedCables)
                setSelectedColumns(cableColumns)
                return matchedRows || emptyRowData
            }

        } else if (itemTypeFilter) {
            switch (itemTypeFilter) {
                case ItemType.BOOK: {
                    if (!inventoryItemGroups?.books)
                        return emptyRowData

                    const matchedBookGroups = getMatchedObjects(inventoryItemGroups.books) as BookGroup[]
                    // const matchedRows: BookRow[] = getMatchedRows(matchedBookGroups)
                    const matchedRows: BookRow[] = getMatchedBookRows(matchedBookGroups)
                    setSelectedColumns(bookColumns)
                    return matchedRows || emptyRowData
                }
                case ItemType.DEVICE: {
                    if (!inventoryItemGroups?.devices)
                        return emptyRowData

                    const matchedDeviceGroups = getMatchedObjects(inventoryItemGroups.devices) as DeviceGroup[]
                    // const matchedRows = getMatchedRows(matchedDeviceGroups)
                    const matchedRows = getMatchedDeviceRows(matchedDeviceGroups)
                    setSelectedColumns(deviceColumns)
                    return matchedRows || emptyRowData
                }
                case ItemType.EQUIPMENT: {
                    if (!inventoryItemGroups?.equipment)
                        return emptyRowData

                    const matchedEquipmentGroups = getMatchedObjects(inventoryItemGroups.equipment) as EquipmentGroup[]
                    // const matchedRows = getMatchedRows(matchedEquipmentGroups)
                    const matchedRows = getMatchedEquipmentRows(matchedEquipmentGroups)
                    setSelectedColumns(equipmentColumns)
                    return matchedRows || emptyRowData
                }
                case ItemType.CABLE: {
                    if (!inventoryItemGroups?.cables)
                        return emptyRowData

                    const matchedCableGroups = getMatchedObjects(inventoryItemGroups.cables) as IO_CableGroup[]
                    // const matchedRows = getMatchedRows(matchedCableGroups)
                    const matchedRows = getMatchedCableRows(matchedCableGroups)
                    setSelectedColumns(cableColumns)
                    return matchedRows || emptyRowData
                }
            }

        } else {
            // iterate through all inventory groups and search them for a matching value,
            // returning all matched item groups into an array one layer shallower
            // (e.g., [book, book, device, cable, ...])
            const matchedGroups = Object.values(inventoryItemGroups).flatMap(itemGroups => {
                return itemGroups.filter((itemGroup: Object) => objectContainsSearchValue(itemGroup))
            })
            const matchedRows: DefaultRow[] = matchedGroups.map(itemGroup => {
                let name = ""
                let itemType = ""
                let id = ""
                if ("bookId" in itemGroup) {
                    id = itemGroup.bookId
                    name = itemGroup.title
                    itemType = ItemType.BOOK
                } else if ("deviceId" in itemGroup) {
                    id = itemGroup.deviceId
                    name = itemGroup.name
                    itemType = ItemType.DEVICE
                } else if ("equipmentId" in itemGroup) {
                    id = itemGroup.equipmentId
                    name = itemGroup.name
                    itemType = ItemType.EQUIPMENT
                } else if ("cableId" in itemGroup) {
                    id = itemGroup.cableId
                    name = itemGroup.type
                    itemType = ItemType.CABLE
                }
                return {
                    id,
                    availability: `${itemGroup.numAvailable}/${itemGroup.numTotal}`,
                    name,
                    itemType
                }
            })
            setSelectedColumns(defaultColumns)
            return matchedRows || emptyRowData
        }

        return emptyRowData
    }



    // TODO evaluate availability string for future formatting: Number.parseFloat("1/20") > 0 

    return (
        <div>
            <button type="button" onMouseUp={() => filterByItemType(ItemType.BOOK)}>
                {ItemType.BOOK}
            </button>
            <button type="button" onMouseUp={() => filterByItemType(ItemType.DEVICE)}>
                {ItemType.DEVICE}
            </button>
            <button type="button" onMouseUp={() => filterByItemType(ItemType.EQUIPMENT)}>
                {ItemType.EQUIPMENT}
            </button>
            <button type="button" onMouseUp={() => filterByItemType(ItemType.CABLE)}>
                {ItemType.CABLE}
            </button>
            <br />
            <br />

            {"Applied Filters: "}
            {itemTypeFilterButton &&
                <button type="button" onMouseUp={() => filterByItemType()}>
                    {itemTypeFilterButton}
                </button>
            }
            {itemGroupFilterButton &&
                <button type="button" onMouseUp={() => filterByItemGroup()}>
                    {itemGroupFilterButton}
                </button>
            }
            <br />
            <button type="button" onMouseUp={clearAllFilters}>Clear All</button>
            <br />
            <br />

            <input
                type="search"
                id="search"
                autoComplete="off"
                placeholder="Search..."
                value={searchFilter}
                onChange={handleSearchChange}
                spellCheck={false}
            />
            <br />

            <div className="ag-theme-alpine" style={{ height: 400, width: "100%" }}>
                <AgGridReact
                    onGridReady={({ api }) => gridReference.current = api}
                    onFirstDataRendered={restoreTableState}
                    onPaginationChanged={handlePageChange}
                    pagination={true}
                    paginationPageSize={10}
                    paginationPageSizeSelector={[10, 25, 50, 100]}
                    columnDefs={selectedColumns}
                    rowData={rowData}
                    onRowClicked={handleRowClick}
                    rowClassRules={rowClassRules}
                />
            </div>
        </div>
    )
}
