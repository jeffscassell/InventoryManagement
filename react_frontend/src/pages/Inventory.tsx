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
import {
    ItemTypes,
    BookGroup, Book,
    DeviceGroup, Device,
    EquipmentGroup, Equipment,
    CableGroup, Cable,
    InventoryItem,
    ItemGroup
} from '../types'



//! current bugs to fix
// 1. go to second page of table, select item, de-select item. page in the url indicates 2nd page, but displayed page is 1st again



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

    /*

    1. fetch all the inventory group data (one giant structure)
        reason: can be cached pretty easily, since it's only a single (albeit large) piece of data.
        will be slow to load the first time (maybe), but every subsequent call from any user will
        be (basically) instant until the database changes, and the cache needs to be rebuilt/modified

        data: {
            books: [],
            equipment: [],
            cables: [],
            devices: []
        }
        
    2. check for filter (item, item type, and search) or page parameters
    
    3. if parameters found, apply to data set

    4. filtering
    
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
    
    5. display filtered rows
    
    default columns with no filters: name, item type, quantity

    TODO convert to using objects to greatly simplify processing
    
    */

    const [searchParameters, setSearchParameters] = useSearchParams()
    const navigate = useNavigate()
    const axiosPrivate = useAxiosPrivate()
    const gridReference = React.useRef<GridApi>()

    // different table columns for different filter criteria
    const defaultColumns = useMemo(() => ([
        { field: "id", hide: true },
        { field: "availability", flex: 1 },
        { field: "name", flex: 3 },
        { field: "itemType", flex: 1, hide: false }
    ]), [])
    const bookColumns = useMemo(() => [
        { field: "bookId", hide: true },
        { field: "inventorySerial", hide: true },
        { field: "itemType", hide: true },
        { field: "availability", flex: 1 },
        { field: "title", flex: 3 },
        { field: "authors", flex: 2 },
        { field: "edition", flex: 1 },
        { field: "year", flex: 1 },
        { field: "pageCount", flex: 1 }
    ], [])
    const deviceColumns = useMemo(() => [
        { field: "deviceId", hide: true },
        { field: "inventorySerial", hide: true },
        { field: "itemType", hide: true },
        { field: "availability", flex: 1 },
        { field: "name", flex: 3 },
        { field: "manufacturer", flex: 2 },
        { field: "type", flex: 1 },
        { field: "model", flex: 1 },
        { field: "version", flex: 1 }
    ], [])
    const equipmentColumns = useMemo(() => [
        { field: "deviceId", hide: true },
        { field: "inventorySerial", hide: true },
        { field: "itemType", hide: true },
        { field: "availability", flex: 1 },
        { field: "name", flex: 3 },
        { field: "manufacturer", flex: 2 },
        { field: "type", flex: 1 }
    ], [])
    const cableColumns = useMemo(() => [
        { field: "cableId", hide: true },
        { field: "inventorySerial", hide: true },
        { field: "itemType", hide: true },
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

    // search filters
    const [currentPage, setCurrentPage] = React.useState(Number(searchParameters.get("page")) || 0)
    const [itemFilter, setItemFilter] = React.useState(searchParameters.get("item") || "")
    const [itemTypeFilter, setItemTypeFilter] = React.useState(searchParameters.get("itemType") || "")
    const [searchFilter, setSearchFilter] = React.useState(searchParameters.get("search") || "")

    // display the chosen filters so they can be cleared with buttons
    const [itemFilterButton, setItemFilterButton] = React.useState("")
    const [itemTypeFilterButton, setItemTypeFilterButton] = React.useState("")

    // table data
    const [selectedColumns, setSelectedColumns] = React.useState<Object[]>([])
    const [rowData, setRowData] = React.useState<Object[]>([])

    const [feedback, setFeedback] = React.useState("")
    
    //============================
    // Keep URL parameters and filter
    // buttons updated, and process
    // any filtering necessary
    //============================

    // fetch all item groups on inital load
    React.useEffect(() => {
        fetchItemGroups()
    }, [])
    

    // if an item is selected, fetch items, update URL and filter button
    React.useEffect(() => {
        if (itemFilter){
            const itemParam = itemFilter.split("-")
            const itemType = itemParam[0]
            const itemId = itemParam[1]
            
            fetchItems(itemType, itemId)
            updateItemFilterParam(itemType, itemId)
            setItemFilterButtonName(itemType, itemId)  // needs itemGroups to be populated
        } else {
            updateItemFilterParam()
            setItemFilterButton("")
        }
    }, [itemFilter])


    // can't update item filter button until itemgroup populates,
    // so initial load won't work and this is necessary
    // todo if I knew more about async programming i could probably fix this in
    // todo a more succinct way
    React.useEffect(() => {
        if (itemGroups && itemFilter && !itemFilterButton) {
            const itemParam = itemFilter.split("-")
            const itemType = itemParam[0]
            const itemId = itemParam[1]
            setItemFilterButtonName(itemType, itemId)  // needs itemGroups to be populated
        }
    }, [itemGroups])


    React.useEffect(() => {
        updateItemTypeFilterParam()
    }, [itemTypeFilter])


    React.useEffect(() => {
        updateSearchFilterParam()
    }, [searchFilter])
    

    React.useEffect(() => {
        updateCurrentPageParam()
    }, [currentPage])


    // Actually perform the filtering and update the table
    React.useEffect(() => {
        setRowData(getFilteredRows())
        restoreTablePageLocation()
    }, [items, itemGroups, itemFilter, itemTypeFilter, searchFilter])


    function updateItemFilterParam(itemType?: string, itemId?: string) {
        if (itemType && itemId) {
            setSearchParameters(oldParams => {
                oldParams.set("item", `${itemType}-${itemId}`)
                return oldParams
            })
        } else {
            setSearchParameters(oldParams => {
                oldParams.delete("item")
                return oldParams
            })
        }
    }

    function updateItemTypeFilterParam() {
        if (itemTypeFilter) {
            setSearchParameters(oldParams => {
                oldParams.set("itemType", itemTypeFilter)
                return oldParams
            })
            setItemTypeFilterButton(itemTypeFilter)
        } else {
            setSearchParameters(oldParams => {
                oldParams.delete("itemType")
                return oldParams
            })
            setItemTypeFilterButton("")
        }
    }

    function updateSearchFilterParam() {
        setSearchParameters(oldParams => {
            oldParams.set("search", searchFilter)
            return oldParams
        })
    }

    function updateCurrentPageParam() {
        setSearchParameters(oldParams => {
            oldParams.set("page", String(currentPage))
            return oldParams
        })
    }

    function setItemFilterButtonName(itemType: string, id: string) {

        switch (itemType) {
            case ItemTypes.BOOK:
                if (!itemGroups?.books)
                    return
                const book: BookGroup | undefined = itemGroups.books.find(bookGroup =>
                    bookGroup.id === id)
                if (book) {
                    setItemFilterButton(book.title)
                }
                break
            case ItemTypes.DEVICE:
                if (!itemGroups?.devices)
                    return
                const device: DeviceGroup | undefined = itemGroups.devices.find(deviceGroup =>
                    deviceGroup.id === id)
                if (device) {
                    setItemFilterButton(device.name)
                }
                break
            case ItemTypes.EQUIPMENT:
                if (!itemGroups?.equipment)
                    return
                const equipment: EquipmentGroup | undefined = itemGroups.equipment.find(equipmentGroup =>
                    equipmentGroup.id === id)
                if (equipment) {
                    setItemFilterButton(equipment.name)
                }
                break
            case ItemTypes.CABLE:
                if (!itemGroups?.cables)
                    return
                const cable: CableGroup | undefined = itemGroups.cables.find(cableGroup =>
                    cableGroup.id === id)
                if (cable) {
                    setItemFilterButton(cable.type)
                }
                break
        }
    }

    //=================
    // Fetches from API
    //=================

    // query the database for all item groups data (default view when page loads, big request)
    //! if performance is an issue, implement this as a button and memoize; otherwise, it happens every time the page loads
    //! in the useEffect at the top
    async function fetchItemGroups() {
        try {
            const response = await axiosPrivate.get("/api/inventory")
            const itemGroups = response.data?.itemGroups
            setItemGroups(itemGroups)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
            }
        }
    }


    // fetch all instances of a single item
    async function fetchItems(itemType: string, itemId: string) {
        try {
            const response = await axiosPrivate.get(`/api/allItems/${itemType}/${itemId}`)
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

    //===============
    // Misc Functions
    //===============

    function restoreTablePageLocation() {
        // todo not working all the time

        // set the table's page if user is navigating back from somewhere else
        // and only if it was on a different page than starting
        if (gridReference.current) {
            if (currentPage !== 0)
                gridReference.current.paginationGoToPage(currentPage)
        }
    }


    function handleSearchChange(event: React.ChangeEvent<HTMLInputElement>) {
        const value = event.target.value

        setSearchFilter(value)
    }


    function handlePageChange(event: PaginationChangedEvent) {
        // only update the current page when the page is actually changed
        // (not during rendering process)
        if (gridReference.current && event.newPage) {
            const page = gridReference.current?.paginationGetCurrentPage()
            // if (page !== 0)
            setCurrentPage(page)
        }
    }


    function handleRowClick(event: RowClickedEvent) {
        const itemType = event.data.itemType

        // if we don't have an item filter (e.g., Books-1), we are looking at the default view
        if (!itemFilter) {
            const itemId = event.data.id
            setItems([])
            setItemFilter(`${itemType}-${itemId}`)
        }

        // if clicking a singular item, navigate to item's page via serial
        if (itemFilter) {
            navigate(`/item/${event.data.inventorySerial}`)
        }
    }

    //==========
    // Filtering
    //==========


    function clearAllFilters() {
        setItemFilter("")
        setItemTypeFilter("")
    }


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
            // todo remove <isAvailable> bool from items? <currentHolder> already tells us if it's available...
            
            if ("isAvailable" in object)
                return object.isAvailable ? "Yes" : "No"
            else if ("numAvailable" in object && "numTotal" in object)
                return `${object.numAvailable}/${object.numTotal}`
            return "ERROR"
        }

        function getInventorySerial(obj: InventoryItem | ItemGroup): string | null {
            if ("inventorySerial" in obj)
                return obj.inventorySerial
            else
                return null
        }

        function getMatchedBookRows(books: BookGroup[] | Book[]) {
            return books.map(book => {
                const availability = makeAvailabilityString(book)
                const inventorySerial = getInventorySerial(book)

                let authors = book.authors[0]
                if (book.authors.length > 1)
                    book.authors.slice(1).forEach(author => {
                        authors = `${authors}, ${author}`
                    })

                return {
                    id: book.id,
                    inventorySerial,
                    itemType: book.itemType,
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
                const inventorySerial = getInventorySerial(device)

                return {
                    id: device.id,
                    inventorySerial,
                    itemType: device.itemType,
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
                const inventorySerial = getInventorySerial(singleEquipment)

                return {
                    id: singleEquipment.id,
                    inventorySerial,
                    itemType: singleEquipment.itemType,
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
                const inventorySerial = getInventorySerial(cable)

                return {
                    id: cable.id,
                    inventorySerial,
                    itemType: cable.itemType,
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
        if (itemFilter) {
            if (items.length === 0)
                return emptyRowData

            if (items[0].itemType === ItemTypes.BOOK) {
                const matchedBooks = getMatchedObjects(items) as Book[]
                const matchedRows: BookRow[] = getMatchedBookRows(matchedBooks)
                setSelectedColumns(bookColumns)
                return matchedRows || emptyRowData
            } else if (items[0].itemType === ItemTypes.DEVICE) {
                const matchedDevices = getMatchedObjects(items) as Device[]
                const matchedRows: DeviceRow[] = getMatchedDeviceRows(matchedDevices)
                setSelectedColumns(deviceColumns)
                return matchedRows || emptyRowData
            } else if (items[0].itemType === ItemTypes.EQUIPMENT) {
                const matchedEquipment = getMatchedObjects(items) as Equipment[]
                const matchedRows: EquipmentRow[] = getMatchedEquipmentRows(matchedEquipment)
                setSelectedColumns(equipmentColumns)
                return matchedRows || emptyRowData
            } else if (items[0].itemType === ItemTypes.CABLE) {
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
                return itemGroups.filter((itemGroup: ItemGroup) => objectContainsSearchValue(itemGroup))
            })
            const matchedRows: DefaultRow[] = matchedGroups.map(itemGroup => {
                let id = ""
                let name = ""
                if (itemGroup.itemType === ItemTypes.BOOK) {
                    id = itemGroup.id
                    name = itemGroup.title
                } else if (itemGroup.itemType === ItemTypes.DEVICE) {
                    id = itemGroup.id
                    name = itemGroup.name
                } else if (itemGroup.itemType === ItemTypes.EQUIPMENT) {
                    id = itemGroup.id
                    name = itemGroup.name
                } else if (itemGroup.itemType === ItemTypes.CABLE) {
                    id = itemGroup.id
                    name = itemGroup.type
                }
                return {
                    id,
                    availability: `${itemGroup.numAvailable}/${itemGroup.numTotal}`,
                    name,
                    itemType: itemGroup.itemType
                }
            })
            setSelectedColumns(defaultColumns)
            return matchedRows || emptyRowData
        }

        return emptyRowData
    }


    return (
        <div id="inventory">
            Type Filters:
            <br />
            <div className="type-filter-row">
                <button
                    type="button" className="button type-filter-button"
                    onMouseUp={() => setItemTypeFilter(ItemTypes.BOOK)}
                >
                    {ItemTypes.BOOK}
                </button>
                <button
                    type="button" className="button type-filter-button"
                    onMouseUp={() => setItemTypeFilter(ItemTypes.DEVICE)}
                >
                    {ItemTypes.DEVICE}
                </button>
                <button
                    type="button" className="button type-filter-button"
                    onMouseUp={() => setItemTypeFilter(ItemTypes.EQUIPMENT)}
                >
                    {ItemTypes.EQUIPMENT}
                </button>
                <button
                    type="button" className="button type-filter-button"
                    onMouseUp={() => setItemTypeFilter(ItemTypes.CABLE)}
                >
                    {ItemTypes.CABLE}
                </button>
            </div>
            <br />

            Applied Filters:
            {itemTypeFilterButton &&
                <button
                    className="button type-filter-button" type="button"
                    onMouseUp={() => setItemTypeFilter("")}
                >
                    {itemTypeFilterButton}
                </button>
            }
            {itemFilterButton &&
                <button
                    className="button type-filter-button" type="button"
                    onMouseUp={() => setItemFilter("")}
                >
                    {itemFilterButton}
                </button>
            }
            <br />
            <button
                className="button type-filter-button type-filter-row" type="button"
                onMouseUp={clearAllFilters}
            >
                Clear All
            </button>
            <br />
            <br />

            {feedback && <p className="feedback">{feedback}</p>}

            <input
                type="search"
                id="search"
                autoComplete="off"
                placeholder="Search..."
                value={searchFilter}
                onChange={handleSearchChange}
                spellCheck={false}
                style={{ marginBottom: "10px", height: "25px" }}
            />
            <br />

            <div className="ag-theme-alpine" style={{ height: 400, width: "100%" }}>
                <AgGridReact
                    onGridReady={({ api }) => gridReference.current = api}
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
