import React, { useMemo } from 'react'
import { useNavigate, useSearchParams } from "react-router-dom"

import { AgGridReact } from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, GridApi, GridReadyEvent, PaginationChangedEvent, RowClickedEvent, ValueGetterParams } from 'ag-grid-community'

import { ItemType } from './ItemDetail'
import { InventoryCols } from '../types'
import { BookGroup, DeviceGroup, EquipmentGroup, inventory, IO_CableGroup, sampleInventoryGroupsData } from '../sampleItems'
import Text from '../components/inputs/Text'



interface InventoryGroups {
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
    const gridReference = React.useRef<GridApi>()

    // search filters
    const currentPage = Number(searchParameters.get("page")) || 0
    const selectedGroupFilter = searchParameters.get("group") || ""
    const itemTypeFilter = searchParameters.get("itemType") || ""
    const searchFilter = searchParameters.get("search") || ""

    // different table columns for different filter criteria
    const defaultColumns = useMemo(() => ([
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

    const [inventoryGroups, setInventoryGroups] = React.useState<InventoryGroups>()
    const [selectedColumns, setSelectedColumns] = React.useState<Object[]>([])
    const [rowData, setRowData] = React.useState<Object[]>([])



    React.useEffect(() => {
        // TODO fetch inventory groups data from API
        setInventoryGroups(sampleInventoryGroupsData)
    }, [])

    // keep table updated when inventory or any search options change
    React.useEffect(() => {
        setRowData(getFilteredRows())
    }, [inventoryGroups, searchFilter, itemTypeFilter, selectedGroupFilter])



    function filterByItemType(itemType?: string) {
        setSearchParameters(oldParams => {
            if (itemTypeFilter === itemType || !itemType)
                oldParams.delete("itemType")
            else
                oldParams.set("itemType", itemType)
            return oldParams
        })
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

    function resumePagePosition() {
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

    function handleRowClick() {
        // if clicking a group, set parameter
        // change table data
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

        if (!inventoryGroups)
            return emptyRowData

        if (selectedGroupFilter) {
            //

        } else if (itemTypeFilter) {
            //! could use a switch statement for optimization if needed
            if (itemTypeFilter === "book") {
                if (!inventoryGroups?.books)
                    return emptyRowData

                const matchedBookGroups = inventoryGroups.books.filter(bookGroup =>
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

            } else if (itemTypeFilter === "device") {
                if (!inventoryGroups?.devices)
                    return emptyRowData

                const matchedDeviceGroups = inventoryGroups.devices.filter(deviceGroup =>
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

            } else if (itemTypeFilter === "equipment") {
                if (!inventoryGroups?.equipment)
                    return emptyRowData

                const matchedEquipmentGroups = inventoryGroups.equipment.filter(equipmentGroup =>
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

            } else if (itemTypeFilter === "cable") {
                if (!inventoryGroups?.cables)
                    return emptyRowData

                const matchedCableGroups = inventoryGroups.cables.filter(cableGroup =>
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

        } else {
            // iterate through all inventory groups and search them for a matching value,
            // returning all matched item groups into an array one layer less deep
            // (e.g., [book, book, device, cable, ...])
            const matchedGroups = Object.values(inventoryGroups).flatMap(itemGroups => {
                return itemGroups.filter((itemGroup: Object) => objectContainsSearchValue(itemGroup))
            })
            const matchedRows: DefaultRow[] = matchedGroups.map(itemGroup => {
                let name, itemType = ""
                if ("bookId" in itemGroup) {
                    name = itemGroup.title
                    itemType = "Book"
                } else if ("deviceId" in itemGroup) {
                    name = itemGroup.name
                    itemType = "Device"
                } else if ("equipmentId" in itemGroup) {
                    name = itemGroup.name
                    itemType = "Equipment"
                } else if ("cableId" in itemGroup) {
                    name = itemGroup.type
                    itemType = "Cable"
                }
                return {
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
            <button type="button" onMouseUp={() => filterByItemType("book")}>Books</button>
            <button type="button" onMouseUp={() => filterByItemType("device")}>Devices</button>
            <button type="button" onMouseUp={() => filterByItemType("equipment")}>Equipment</button>
            <button type="button" onMouseUp={() => filterByItemType("cable")}>Cables</button>
            <button type="button" onMouseUp={() => filterByItemType()}>Clear</button>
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
                    onFirstDataRendered={resumePagePosition}
                    onPaginationChanged={handlePageChange}
                    pagination={true}
                    paginationPageSize={10}
                    paginationPageSizeSelector={[10, 25, 50, 100]}
                    columnDefs={selectedColumns}
                    rowData={rowData}
                />
            </div>
        </div>
    )
}
