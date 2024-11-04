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

import useAxiosPrivate from '../hooks/useAxiosPrivate'
import { ItemTypes } from '../types'

// todo remove after development
import {
    BookGroup,
    DeviceGroup,
    EquipmentGroup,
    CableGroup
} from '../sampleItems'
import { Book, Equipment, Cable as Cable, Device } from '../sampleItems'



interface InventoryItemGroups {
    books: BookGroup[] | null,
    cables: CableGroup[] | null,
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

    1. fetch all the inventory group data (one giant structure)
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

    4. display filtered rows

    TODO convert to using objects to greatly simplify processing
        
    */

    const [searchParameters, setSearchParameters] = useSearchParams()
    const navigate = useNavigate()
    const axiosPrivate = useAxiosPrivate()
    const gridReference = React.useRef<GridApi>()

    // search filters
    const currentPage = Number(searchParameters.get("page")) || 0
    const selectedItemFilter = searchParameters.get("item") || ""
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
    const [itemGroups, setItemGroups] = React.useState<InventoryItemGroups>()
    const [items, setItems] = React.useState<Book[] | Device[] | Equipment[] | Cable[]>([])

    // display the chosen filters so they can be cleared with buttons
    const [itemTypeFilterButton, setItemTypeFilterButton] = React.useState("")
    const [itemFilterButton, setItemFilterButton] = React.useState("")

    // table data
    const [selectedColumns, setSelectedColumns] = React.useState<Object[]>([])
    const [rowData, setRowData] = React.useState<Object[]>([])

    const [feedback, setFeedback] = React.useState("")


    // fetch item groups from backend
    React.useEffect(() => {
        async function fetchItemGroups(){
            const response = await axiosPrivate.get("/inventory")
            const itemGroups = response.data?.itemGroups
            setItemGroups(itemGroups)
        }

        try {
            fetchItemGroups()
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                // const status = error.response?.status
                const message = error.response?.data?.message
                setFeedback(message)
            }
        }
    }, [])

    // keep table updated when inventory or any filters change
    React.useEffect(() => {
        setRowData(getFilteredRows())
    }, [itemGroups, items, searchFilter, itemTypeFilter, selectedItemFilter])



    function restoreTableState() {
        // set the table's page if user is navigating back from somewhere else
        // and only if it was on a different page than starting
        if (gridReference.current) {
            if (currentPage !== 0)
                gridReference.current.paginationGoToPage(currentPage)
        }
    }

    // fetch all items of a single group
    async function fetchItems(itemType: string, itemId: string) {
        try {
            const response = await axiosPrivate.get(`/allItems/${itemType}/${itemId}`)
            const items = response.data
            setItems(items)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
            }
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

    function filterByItem(itemType?: string, itemId?: string) {
        if (!itemGroups)
            throw Error

        if (itemType && itemId) {
            setSearchParameters(oldParams => {
                oldParams.set("item", `${itemType}-${itemId}`)
                return oldParams
            })

            switch (itemType) {
                case ItemTypes.BOOK:
                    if (!itemGroups?.books)
                        throw Error
                    const book: BookGroup | undefined = itemGroups?.books.find(bookGroup =>
                        bookGroup.bookId === itemId)
                    if (book) {
                        setItemFilterButton(book.title)
                        fetchItems(ItemTypes.BOOK, book.bookId)
                    }
                    break
                case ItemTypes.DEVICE:
                    if (!itemGroups?.devices)
                        throw Error
                    const device: DeviceGroup | undefined = itemGroups?.devices.find(deviceGroup =>
                        deviceGroup.deviceId === itemId)
                    if (device) {
                        setItemFilterButton(device.name)
                        fetchItems(ItemTypes.DEVICE, device.deviceId)
                    }
                    break
                case ItemTypes.EQUIPMENT:
                    if (!itemGroups?.equipment)
                        throw Error
                    const equipment: EquipmentGroup | undefined = itemGroups?.equipment.find(equipmentGroup =>
                        equipmentGroup.equipmentId === itemId)
                    if (equipment) {
                        setItemFilterButton(equipment.name)
                        fetchItems(ItemTypes.EQUIPMENT, equipment.equipmentId)
                    }
                    break
                case ItemTypes.CABLE:
                    if (!itemGroups?.cables)
                        throw Error
                    const cable: CableGroup | undefined = itemGroups?.cables.find(cableGroup =>
                        cableGroup.cableId === itemId)
                    if (cable) {
                        setItemFilterButton(cable.type)
                        fetchItems(ItemTypes.CABLE, cable.cableId)
                    }
                    break
            }
        } else {
            setSearchParameters(oldParams => {
                oldParams.delete("item")
                return oldParams
            })

            setItemFilterButton("")
        }
    }

    function clearAllFilters() {
        filterByItem()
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
        // if itemType isn't in the row, it means we're looking at a specific item type, so pull it from filter
        const itemType = event.data.itemType || itemTypeFilter

        // if clicking a group, set group filter
        if (!selectedItemFilter) {
            filterByItem(itemType, event.data.id)
        }

        // if clicking a singular item, navigate to item page via serial
        if (selectedItemFilter) {
            navigate(`/item/${event.data.inventorySerial}`)
        }
    }

    // query the database again for groups data (in case its become outdated, such as new items added, checked out, etc.)
    //! if performance is an issue, implement this as a button; otherwise, it happens every time the page loads
    // function refreshDatabase() {
    //     // fetch inventory groups data from API
    // }

    //! could use some optimization, maybe with classes
    function getFilteredRows() {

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

                return false
            })
        }

        function getMatchedObjects(objects: Object[]) {
            return objects.filter(object => objectContainsSearchValue(object))
        }

        function makeAvailabilityString(object: Object) {
            if ("isAvailable" in object)
                return object.isAvailable ? "Yes" : "No"
            else if ("numAvailable" in object && "numTotal" in object)
                return `${object.numAvailable}/${object.numTotal}`
            return "ERROR"
        }

        function getMatchedBookRows(books: BookGroup[] | Book[]) {
            return books.map(book => {
                const availability = makeAvailabilityString(book)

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
                const availability = makeAvailabilityString(device)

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
                const availability = makeAvailabilityString(singleEquipment)

                return {
                    id: singleEquipment.equipmentId,
                    availability,
                    name: singleEquipment.name,
                    manufacturer: singleEquipment.manufacturer,
                    type: singleEquipment.type
                }
            })
        }

        function getMatchedCableRows(cables: CableGroup[] | Cable[]) {
            return cables.map(cable => {
                const availability = makeAvailabilityString(cable)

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

        if (!itemGroups)
            return emptyRowData

        // item filter is selected
        if (selectedItemFilter) {
            if (items.length === 0)
                return emptyRowData

            if ("bookId" in items[0]) {
                const matchedBooks = getMatchedObjects(items) as Book[]
                const matchedRows: BookRow[] = getMatchedBookRows(matchedBooks)
                setSelectedColumns(bookColumns)
                return matchedRows || emptyRowData
            } else if ("deviceId" in items[0]) {
                const matchedDevices = getMatchedObjects(items) as Device[]
                const matchedRows: DeviceRow[] = getMatchedDeviceRows(matchedDevices)
                setSelectedColumns(deviceColumns)
                return matchedRows || emptyRowData
            } else if ("equipmentId" in items[0]) {
                const matchedEquipment = getMatchedObjects(items) as Equipment[]
                const matchedRows: EquipmentRow[] = getMatchedEquipmentRows(matchedEquipment)
                setSelectedColumns(equipmentColumns)
                return matchedRows || emptyRowData
            } else if ("cableId" in items[0]) {
                const matchedCables = getMatchedObjects(items) as Cable[]
                const matchedRows: CableRow[] = getMatchedCableRows(matchedCables)
                setSelectedColumns(cableColumns)
                return matchedRows || emptyRowData
            }

        // item type filter is selected
        } else if (itemTypeFilter) {
            switch (itemTypeFilter) {
                case ItemTypes.BOOK: {
                    if (!itemGroups?.books)
                        return emptyRowData

                    const matchedBookGroups = getMatchedObjects(itemGroups.books) as BookGroup[]
                    // const matchedRows: BookRow[] = getMatchedRows(matchedBookGroups)
                    const matchedRows: BookRow[] = getMatchedBookRows(matchedBookGroups)
                    setSelectedColumns(bookColumns)
                    return matchedRows || emptyRowData
                }
                case ItemTypes.DEVICE: {
                    if (!itemGroups?.devices)
                        return emptyRowData

                    const matchedDeviceGroups = getMatchedObjects(itemGroups.devices) as DeviceGroup[]
                    // const matchedRows = getMatchedRows(matchedDeviceGroups)
                    const matchedRows = getMatchedDeviceRows(matchedDeviceGroups)
                    setSelectedColumns(deviceColumns)
                    return matchedRows || emptyRowData
                }
                case ItemTypes.EQUIPMENT: {
                    if (!itemGroups?.equipment)
                        return emptyRowData

                    const matchedEquipmentGroups = getMatchedObjects(itemGroups.equipment) as EquipmentGroup[]
                    // const matchedRows = getMatchedRows(matchedEquipmentGroups)
                    const matchedRows = getMatchedEquipmentRows(matchedEquipmentGroups)
                    setSelectedColumns(equipmentColumns)
                    return matchedRows || emptyRowData
                }
                case ItemTypes.CABLE: {
                    if (!itemGroups?.cables)
                        return emptyRowData

                    const matchedCableGroups = getMatchedObjects(itemGroups.cables) as CableGroup[]
                    // const matchedRows = getMatchedRows(matchedCableGroups)
                    const matchedRows = getMatchedCableRows(matchedCableGroups)
                    setSelectedColumns(cableColumns)
                    return matchedRows || emptyRowData
                }
            }

        // no filters applied
        } else {
            // iterate through all inventory groups and search them for a matching value,
            // returning all matched item groups into an array one layer shallower
            // (e.g., [book, book, device, cable, ...])
            const matchedGroups = Object.values(itemGroups).flatMap(itemGroups => {
                return itemGroups.filter((itemGroup: Object) => objectContainsSearchValue(itemGroup))
            })
            const matchedRows: DefaultRow[] = matchedGroups.map(itemGroup => {
                let name = ""
                let itemType = ""
                let id = ""
                if ("bookId" in itemGroup) {
                    id = itemGroup.bookId
                    name = itemGroup.title
                    itemType = ItemTypes.BOOK
                } else if ("deviceId" in itemGroup) {
                    id = itemGroup.deviceId
                    name = itemGroup.name
                    itemType = ItemTypes.DEVICE
                } else if ("equipmentId" in itemGroup) {
                    id = itemGroup.equipmentId
                    name = itemGroup.name
                    itemType = ItemTypes.EQUIPMENT
                } else if ("cableId" in itemGroup) {
                    id = itemGroup.cableId
                    name = itemGroup.type
                    itemType = ItemTypes.CABLE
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


    return (
        <div>
            <button type="button" onMouseUp={() => filterByItemType(ItemTypes.BOOK)}>
                {ItemTypes.BOOK}
            </button>
            <button type="button" onMouseUp={() => filterByItemType(ItemTypes.DEVICE)}>
                {ItemTypes.DEVICE}
            </button>
            <button type="button" onMouseUp={() => filterByItemType(ItemTypes.EQUIPMENT)}>
                {ItemTypes.EQUIPMENT}
            </button>
            <button type="button" onMouseUp={() => filterByItemType(ItemTypes.CABLE)}>
                {ItemTypes.CABLE}
            </button>
            <br />
            <br />

            {"Applied Filters: "}
            {itemTypeFilterButton &&
                <button type="button" onMouseUp={() => filterByItemType()}>
                    {itemTypeFilterButton}
                </button>
            }
            {itemFilterButton &&
                <button type="button" onMouseUp={() => filterByItem()}>
                    {itemFilterButton}
                </button>
            }
            <br />
            <button type="button" onMouseUp={clearAllFilters}>Clear All</button>
            <br />
            <br />
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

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
