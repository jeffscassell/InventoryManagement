import React from 'react'
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'


interface EquipmentItem {
    inventory_Serial: string,
    equipment_name: string,
    equipment_description: string,
    equipment_type: string,
    equipment_manufacturer: string,
    inventory_location: string
}

export default function EquipmentTable() {
    const [search, setSearch] = React.useState('')
    
    
    const columns: ColDef<EquipmentItem>[] = [
    { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2 , sortable: true },
    { headerName: 'Equipment Name', field: 'equipment_name', flex: 1 , sortable: true},
    { headerName: 'Description', field: 'equipment_description' , flex: 1  , sortable: false },
    { headerName: 'Type', field: 'equipment_type' , flex: 1 , sortable: true},
    { headerName: 'Manufacturer', field: 'equipment_manufacturer' , flex: 1 , sortable: false},
    { headerName: 'Location', field: 'inventory_location', flex: 1 , sortable: false }
    ]

    const inventoryData: EquipmentItem[] = 
    [...Array(10)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        equipment_name: "Equipment " + index,
        equipment_description: "...",
        equipment_type: "Network Access Point",
        equipment_manufacturer: "AWUS",
        inventory_location: "Npb 2.260"
        }
    })
    const [filteredData, setFilteredData] = React.useState<EquipmentItem[]>(inventoryData)

    function handleRowClicked(event: RowClickedEvent<EquipmentItem>) {
        if (event.data){
            console.log('Inventory Serial:', event.data?.inventory_Serial)
        }
        else{
            console.log('No Data Available for this row')
        }
    }

    React.useEffect(()=>
        {
        const result = inventoryData.filter((inventoryItem)=>{
            return (
                inventoryItem.equipment_name.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.equipment_manufacturer.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.equipment_type.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase()) 
            )
        })
        setFilteredData(result)
        },[search])
    return (
    <>
        < div style={{width: '100%'}}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
            
            <div className="inventory" >Equipment</div>

            <input 
            className="search-bar"
            type="text"
            placeholder="Search"
            value={search}
            onChange={(searchEvent)=>(setSearch(searchEvent.target.value))}
            style={{ padding: '5px', width: '200px'}}
            />

            </div>
            <div className="ag-theme-alpine" style={{ height: 400, width: '100%' }}>
                <AgGridReact 
                columnDefs={columns}
                rowData={filteredData}
                pagination
                onRowClicked={handleRowClicked}
                />
            </div>
        </div>
    </>
    )
}
