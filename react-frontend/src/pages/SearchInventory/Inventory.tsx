
import React, { useMemo } from 'react'
import { useNavigate, useSearchParams } from "react-router-dom"
import { AgGridReact } from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'
import { sampleInventoryItems } from '../../sampleItems'
import { ItemType } from '../ItemDetail'
import { InventoryCols } from '../../types'



export default function Inventory() {

    // fetch device, equipment, cable, and book groups (single large data structure)

    // display all groups together
    // allow filtering based on item type via params
    // TODO allow filtering based on any of the data in the table
    // clicking a group will change the dataset of the table (probably via filtered search)
    // searching for a serial will show the associated group

    // should any filters persist between page loads? if so, store variables in session storage rather than params
    // page variable can be in params, don't care if that persists between page loads
    // TODO allow filtering based on item sub-types, like device type, equipment type, etc.



    /*

    1. fetch all the inventory group data (one giant monolith structure)
        reason: can be cached pretty easily, since it's only a single (albeit large) piece of data.
        will be slow to load the first time (maybe), but every subsequent call from any user will be instant until the database
        changes, and the cache needs to be rebuilt

    data: {
        books: [],
        equipment: [],
        cables: [],
        devices: []
    }
        
    2. 


    */







    const navigate = useNavigate()

    const [searchParameters, setSearchParameters] = useSearchParams()
    //const currentPage = Number(searchParameters.get("page")) || 1
    const currentGroup = searchParameters.get("group") || ""
    const search = searchParameters.get("search") || ""

    const columns: ColDef[] = useMemo(() => [
        { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 1, hide: !currentGroup },
        { headerName: 'Item Name', field: 'inventory_displayName', flex: 2, sortable: true },
        { headerName: 'Inventory Type', field: 'inventory_type_displayName', flex: 1, sortable: true },
        { headerName: 'Location', field: 'inventory_location', flex: 1, sortable: false },
        { headerName: 'Quantity', field: 'quantity', hide: Boolean(currentGroup), flex: 1 }
    ], [currentGroup])

    // TODO update so that it doesn't use single massive data dump
    const inventoryData: InventoryCols[] = useMemo(() => {
        return Object.entries(sampleInventoryItems).flatMap(([type, inventoryItems]) => {
            return inventoryItems.map((curInventoryItem: ItemType) => {
                let displayName = ""
                if ('deviceId' in curInventoryItem || 'equipmentId' in curInventoryItem)
                    displayName = curInventoryItem?.name
                if ('bookId' in curInventoryItem)
                    displayName = curInventoryItem?.title
                if ('cableId' in curInventoryItem)
                    displayName = curInventoryItem?.type
                return {
                    inventory_Serial: curInventoryItem.inventorySerial,
                    inventory_displayName: displayName,
                    inventory_type_displayName: type,
                    inventory_location: "Npb 2.260",
                    quantity: 1
                }
            })
        })
    }, [sampleInventoryItems])


    // all groups at initial load to display
    //! callback hell; super confusing
    const groupData = useMemo(() => {
        return inventoryData.filter((inventoryItem, index, arr) => {
            return arr.findIndex(curInventoryItem => {
                return curInventoryItem.inventory_displayName === (inventoryItem.inventory_displayName)
            }) === index
        })
    }, [inventoryData])

    // TODO separate out filtering to its own function
    const [filteredData, setFilteredData] = React.useState<InventoryCols[]>(currentGroup
        ? inventoryData.filter((inventoryItem) => inventoryItem.inventory_displayName.toLowerCase() === (currentGroup.toLowerCase()))
        : groupData)

    function handleRowClicked(event: RowClickedEvent<InventoryCols>) {
        // make typescript linting happy
        if (event.data) {

            console.log('Inventory Serial:', event.data?.inventory_Serial)
            if (!searchParameters.get('group')) {
                setSearchParameters(oldParams => {
                    return {
                        ...oldParams,
                        group: event.data?.inventory_displayName
                    }
                })
            }
            else if (searchParameters.get('group')) {
                navigate(`/item/${event.data?.inventory_Serial}?type=${event.data?.inventory_type_displayName}`)
            }
        }
        // idk if this will ever happen, but in case there's no row data
        else {
            console.log('No Data Available for this row')
        }
    }



    // any time something is searched, or a group is clicked (searchParameters)
    // TODO update to .some method for simplicity and more coverage of searchable terms
    //! may cause performance issues
    React.useEffect(() => {
        const group = searchParameters.get('group')
        const currentSearch = searchParameters.get('search') || ""

        const result = (group ? inventoryData : groupData).filter((inventoryItem) => {
            const matchGroup = group ? inventoryItem.inventory_displayName.toLowerCase() === group.toLowerCase() : true
            const matchSearch =
                inventoryItem.inventory_displayName.toLowerCase().match(currentSearch.toLowerCase()) ||
                inventoryItem.inventory_type_displayName.toLowerCase().match(currentSearch.toLowerCase()) ||
                inventoryItem.inventory_Serial.toLowerCase().match(currentSearch.toLowerCase()) ||
                inventoryItem.inventory_location.toLowerCase().match(currentSearch.toLowerCase())

            return matchGroup && matchSearch
        })
        setFilteredData(result)
    }, [searchParameters]);



    return (
        < div style={{ width: '100%' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                <div className="inventory" >Inventory Items</div>
                <input
                    className="search-bar"
                    type="text"
                    placeholder="Search"
                    value={search}
                    onChange={(searchEvent) => (setSearchParameters(oldParams => {
                        return {
                            ...oldParams,
                            search: searchEvent.target.value,
                            group: searchParameters.get('group')
                        }
                    }))}
                    style={{ padding: '5px', width: '200px' }}
                />
            </div>
            <div className="ag-theme-alpine" style={{ height: 400, width: '100%' }}>
                <AgGridReact
                    pagination={true}
                    paginationPageSize={10}
                    paginationPageSizeSelector={[10, 15, 20, 50, 100]}
                    columnDefs={columns}
                    rowData={filteredData}
                    onRowClicked={handleRowClicked}
                />
            </div>
        </div>
    )
}
