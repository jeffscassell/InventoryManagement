import React from 'react'
import DataTable, { TableColumn } from 'react-data-table-component'


interface IO_CableItem {
    inventory_Serial: string,
    cable_type: string,
    cable_length: string,
    cable_version: string,
    cable_description: string,
    inventory_location: string
}

export default function IO_CableTable() {
    const [filterData, setFilterData] = React.useState(
    {
        number: 10,
        search: "",
        
    }
    )

    
    
    const columns: TableColumn<IO_CableItem>[] = [
    { name: 'Inventory Serial', selector: (row: IO_CableItem) => row.inventory_Serial, sortable: true },
    { name: 'Type', selector: (row: IO_CableItem) => row.cable_type , sortable: true},
    { name: 'Length', selector: (row: IO_CableItem) => row.cable_length , sortable: true},
    { name: 'Version', selector: (row: IO_CableItem) => row.cable_version , sortable: true},
    { name: 'Description', selector: (row: IO_CableItem) => row.cable_description , sortable: false},
    { name: 'Location', selector: (row: IO_CableItem) => row.inventory_location, sortable: false }
    ]

    const inventoryData: IO_CableItem[] = 
    [...Array(filterData.number)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        cable_type: "Ethernet",
        cable_length: 5.5 + "ft",
        cable_version: "3.0",
        cable_description: "...",
        inventory_location: "Npb 2.260"
        }
    })

    return (
    <>
    <div className="io-cable-table">IO Cables</div>
        <DataTable 
        columns={columns}
        data={inventoryData}
        />
    </>
    )
}
