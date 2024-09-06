import React from 'react'
import DataTable, { TableColumn } from 'react-data-table-component'


interface EquipmentItem {
    inventory_Serial: string,
    equipment_description: string,
    equipment_type: string,
    equipment_manufacturer: string,
    inventory_location: string
}

export default function EquipmentTable() {
    const [filterData, setFilterData] = React.useState(
    {
        number: 10,
        search: "",
        
    }
    )

    
    
    const columns: TableColumn<EquipmentItem>[] = [
    { name: 'Inventory Serial', selector: (row: EquipmentItem) => row.inventory_Serial, sortable: true },
    { name: 'Description', selector: (row: EquipmentItem) => row.equipment_description , sortable: false },
    { name: 'Type', selector: (row: EquipmentItem) => row.equipment_type , sortable: true},
    { name: 'Manufacturer', selector: (row: EquipmentItem) => row.equipment_manufacturer , sortable: false},
    { name: 'Location', selector: (row: EquipmentItem) => row.inventory_location, sortable: false }
    ]

    const inventoryData: EquipmentItem[] = 
    [...Array(filterData.number)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        equipment_description: "...",
        equipment_type: "Network Access Point",
        equipment_manufacturer: "AWUS",
        inventory_location: "Npb 2.260"
        }
    })

    return (
    <>
    <div className="equipment-table">Equipment</div>
        <DataTable 
        columns={columns}
        data={inventoryData}
        />
    </>
    )
}
