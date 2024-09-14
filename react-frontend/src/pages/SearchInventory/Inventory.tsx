import React from 'react'
import DataTable, { TableColumn } from 'react-data-table-component'


interface InventoryItem {
    inventory_Serial: string,
    inventory_displayName: string,
    inventory_type_displayName: string,
    inventory_location: string
}

export default function Inventory() {
    const [filterData, setFilterData] = React.useState(
        {
            number: 10,
            search: "",

        }
    )



    const columns: TableColumn<InventoryItem>[] = [
        { name: 'Inventory Serial', selector: (row: InventoryItem) => row.inventory_Serial, sortable: true },
        { name: 'Item Name', selector: (row: InventoryItem) => row.inventory_displayName, sortable: true },
        { name: 'Inventory Type', selector: (row: InventoryItem) => row.inventory_type_displayName, sortable: true },
        { name: 'Location', selector: (row: InventoryItem) => row.inventory_location, sortable: false }
    ]

    const inventoryData: InventoryItem[] =
        [...Array(filterData.number)].map((value, index) => {
            return {
                inventory_Serial: "ICF-100" + index,
                inventory_displayName: "Item " + (index + 1),
                inventory_type_displayName: "Inventory",
                inventory_location: "Npb 2.260"
            }
        })

    return (
        <>
            <div className="inventory">Inventory</div>
            <DataTable
                columns={columns}
                data={inventoryData}
            />
        </>
    )
}
