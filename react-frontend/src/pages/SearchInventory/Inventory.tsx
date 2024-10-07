import React from 'react'
import { AgGridReact } from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'



interface InventoryItem {
    inventory_Serial: string,
    inventory_displayName: string,
    inventory_type_displayName: string,
    inventory_location: string
}

export default function Inventory() {

    // fetch all data (books, equipment, cables, devices)
    // save to session storage
    // other than that initial fetch, only allow manual refresh of all data because it's an expensive call
    // allow filtering data by type category
    // allow filtering by search criteria, including inventorySerial
    // TODO allow customizing of columns used (inventorySerial, availability, etc.)

    const [search, setSearch] = React.useState('')
    const columns: ColDef<InventoryItem>[] = [
        { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2, sortable: true },
        { headerName: 'Item Name', field: 'inventory_displayName', flex: 1, sortable: true },
        { headerName: 'Inventory Type', field: 'inventory_type_displayName', flex: 1, sortable: true },
        { headerName: 'Location', field: 'inventory_location', flex: 1, sortable: false }
    ]
    const inventoryData: InventoryItem[] =
        [...Array(20)].map((value, index) => {
            return {
                inventory_Serial: "ICF-100" + index,
                inventory_displayName: "Item " + (index + 1),
                inventory_type_displayName: "Inventory",
                inventory_location: "Npb 2.260"
            }
        })
    const [filteredData, setFilteredData] = React.useState<InventoryItem[]>(inventoryData)



    function handleRowClicked(event: RowClickedEvent<InventoryItem>) {
        if (event.data)
            console.log('Inventory Serial:', event.data?.inventory_Serial)
        else
            console.log('No Data Available for this row')
    }

    React.useEffect(() => {
        const result = inventoryData.filter((inventoryItem) => (
            inventoryItem.inventory_displayName.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.inventory_type_displayName.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase())
        ))

        setFilteredData(result)
    }, [search])



    return (
        <div style={{ width: '100%' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                <div className="inventory" >Inventory Items</div>
                <input
                    className="search-bar"
                    type="text"
                    placeholder="Search"
                    value={search}
                    onChange={(searchEvent) => (setSearch(searchEvent.target.value))}
                    style={{ padding: '5px', width: '200px' }}
                />
            </div>
            <div className="ag-theme-alpine" style={{ height: 400, width: '100%' }}>
                <AgGridReact
                    pagination={true}
                    paginationPageSize={10}
                    columnDefs={columns}
                    rowData={filteredData}
                    onRowClicked={handleRowClicked}
                />
            </div>
        </div>
    )
}
