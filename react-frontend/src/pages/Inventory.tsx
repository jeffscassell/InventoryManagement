import React, { useMemo } from 'react'
import { useNavigate, useSearchParams } from "react-router-dom"

import { AgGridReact } from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import {
    GridApi,
    PaginationChangedEvent,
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
    bookId: string,
    availability: string,
    title: string,
    authors: string,
    edition: string,
    year: string,
    pageCount: string
}

interface DeviceRow {
    deviceId: string,
    availability: string,
    name: string,
    type: string,
    manufacturer: string,
    model: string,
    version: string
}

interface EquipmentRow {
    equipmentId: string,
    availability: string,
    name: string,
    type: string,
    manufacturer: string
}

interface CableRow {
    cableId: string,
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

    // items queried from the database
    const [inventoryItemGroups, setInventoryGroups] = React.useState<InventoryItemGroups>()
    const [inventoryItems, setInventoryItems] = React.useState<Book[] | Device[] | Equipment[] | IO_Cable[]>([])

    // display the chosen filters so they can be cleared with buttons
    const [itemTypeButton, setItemTypeButton] = React.useState("")
    const [itemGroupButton, setItemGroupButton] = React.useState("")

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



    function filterByItemType(itemType?: string) {
        if (!itemType || itemType === itemTypeFilter) {
            setSearchParameters(oldParams => {
                oldParams.delete("itemType")
                return oldParams
            })
            setItemTypeButton("")
        } else {
            setSearchParameters(oldParams => {
                oldParams.set("itemType", itemType)
                return oldParams
            })
            setItemTypeButton(itemType)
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
                        setItemGroupButton(book.title)
                        fetchItems(ItemType.BOOK, book.bookId)
                    }
                    break
                case ItemType.DEVICE:
                    if (!inventoryItemGroups?.devices)
                        throw Error
                    const device: DeviceGroup | undefined = inventoryItemGroups?.devices.find(deviceGroup =>
                        deviceGroup.deviceId === itemId)
                    if (device) {
                        setItemGroupButton(device.name)
                        fetchItems(ItemType.DEVICE, device.deviceId)
                    }
                    break
                case ItemType.EQUIPMENT:
                    if (!inventoryItemGroups?.equipment)
                        throw Error
                    const equipment: EquipmentGroup | undefined = inventoryItemGroups?.equipment.find(equipmentGroup =>
                        equipmentGroup.equipmentId === itemId)
                    if (equipment) {
                        setItemGroupButton(equipment.name)
                        fetchItems(ItemType.EQUIPMENT, equipment.equipmentId)
                    }
                    break
                case ItemType.CABLE:
                    if (!inventoryItemGroups?.cables)
                        throw Error
                    const cable: IO_CableGroup | undefined = inventoryItemGroups?.cables.find(cableGroup =>
                        cableGroup.cableId === itemId)
                    if (cable) {
                        setItemGroupButton(cable.type)
                        fetchItems(ItemType.CABLE, cable.cableId)
                    }
                    break
            }
        } else {
            setSearchParameters(oldParams => {
                oldParams.delete("group")
                return oldParams
            })

            setItemGroupButton("")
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
        // if clicking a group, set group filter
        if (!selectedGroupFilter) {
            filterByItemGroup(event.data.itemType, event.data.id)
        }

        // if clicking a singular item, navigate to item page via serial
        if (selectedGroupFilter) {
            navigate(`/item/${event.data.inventorySerial}`)
        }
    }

    function restorePagePosition() {
        // set the table's page if user is navigating back from somewhere else
        // and only if it was on a different page than starting
        if (gridReference.current && currentPage !== 0)
            gridReference.current.paginationGoToPage(currentPage)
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

        const emptyRowData: Object[] = []

        if (!inventoryItemGroups)
            return emptyRowData

        if (selectedGroupFilter) {
            //

        } else if (itemTypeFilter) {
            //! could use a switch statement for optimization if needed
            switch (itemTypeFilter) {
                case ItemType.BOOK: {
                    if (!inventoryItemGroups?.books)
                        return emptyRowData

                    const matchedBookGroups = inventoryItemGroups.books.filter(bookGroup =>
                        objectContainsSearchValue(bookGroup))

                    const matchedRows: BookRow[] = matchedBookGroups.map(bookGroup => {
                        let authors = bookGroup.authors[0]
                        if (bookGroup.authors.length > 1)
                            bookGroup.authors.forEach((author, index) => {
                                if (index === 0)
                                    return
                                authors = `${authors}, ${author}`
                            })

                        return {
                            bookId: bookGroup.bookId,
                            availability: `${bookGroup.numAvailable}/${bookGroup.numTotal}`,
                            title: bookGroup.title,
                            authors,
                            edition: bookGroup.edition || "",
                            year: bookGroup.year || "",
                            pageCount: bookGroup.pageCount || ""
                        }
                    })
                    setSelectedColumns(bookColumns)
                    return matchedRows || emptyRowData
                }
                case ItemType.DEVICE: {
                    if (!inventoryItemGroups?.devices)
                        return emptyRowData

                    const matchedDeviceGroups = inventoryItemGroups.devices.filter(deviceGroup =>
                        objectContainsSearchValue(deviceGroup))

                    const matchedRows: DeviceRow[] = matchedDeviceGroups.map(deviceGroup => {
                        return {
                            deviceId: deviceGroup.deviceId,
                            availability: `${deviceGroup.numAvailable}/${deviceGroup.numTotal}`,
                            name: deviceGroup.name,
                            type: deviceGroup.type,
                            manufacturer: deviceGroup.manufacturer,
                            model: deviceGroup.model || "",
                            version: deviceGroup.version || ""
                        }
                    })
                    setSelectedColumns(deviceColumns)
                    return matchedRows || emptyRowData
                }
                case ItemType.EQUIPMENT: {
                    if (!inventoryItemGroups?.equipment)
                        return emptyRowData

                    const matchedEquipmentGroups = inventoryItemGroups.equipment.filter(equipmentGroup =>
                        objectContainsSearchValue(equipmentGroup))

                    const matchedRows: EquipmentRow[] = matchedEquipmentGroups.map(equipmentGroup => {
                        return {
                            equipmentId: equipmentGroup.equipmentId,
                            availability: `${equipmentGroup.numAvailable}/${equipmentGroup.numTotal}`,
                            name: equipmentGroup.name,
                            manufacturer: equipmentGroup.manufacturer,
                            type: equipmentGroup.type
                        }
                    })
                    setSelectedColumns(equipmentColumns)
                    return matchedRows || emptyRowData
                }
                case ItemType.CABLE: {
                    if (!inventoryItemGroups?.cables)
                        return emptyRowData

                    const matchedCableGroups = inventoryItemGroups.cables.filter(cableGroup =>
                        objectContainsSearchValue(cableGroup))

                    const matchedRows: CableRow[] = matchedCableGroups.map(cableGroup => {
                        return {
                            cableId: cableGroup.cableId,
                            availability: `${cableGroup.numAvailable}/${cableGroup.numTotal}`,
                            type: cableGroup.type,
                            length: cableGroup.length,
                            usbConnectorA: cableGroup.usbConnectorA || "",
                            usbConnectorB: cableGroup.usbConnectorB || "",
                            outputVolts: cableGroup.outputVolts || "",
                            outputMilliamps: cableGroup.outputMilliamps || ""
                        }
                    })
                    setSelectedColumns(cableColumns)
                    return matchedRows || emptyRowData
                }
            }

        } else {
            // iterate through all inventory groups and search them for a matching value,
            // returning all matched item groups into an array one layer less deep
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
            {itemGroupButton &&
                <button type="button" onMouseUp={() => filterByItemGroup()}>
                    {itemGroupButton}
                </button>
            }
            {itemTypeButton &&
                <button type="button" onMouseUp={() => filterByItemType()}>
                    {itemTypeButton}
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
                    onFirstDataRendered={restorePagePosition}
                    onPaginationChanged={handlePageChange}
                    pagination={true}
                    paginationPageSize={10}
                    paginationPageSizeSelector={[10, 25, 50, 100]}
                    columnDefs={selectedColumns}
                    rowData={rowData}
                    onRowClicked={handleRowClick}
                />
            </div>
        </div>
    )
}
