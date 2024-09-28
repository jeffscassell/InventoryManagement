import React from 'react'
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'


interface IO_CableItem {
    inventory_Serial: string,
    cable_type: string,
    cable_length: string,
    cable_version: string,
    cable_description: string,
    inventory_location: string
}

export default function IO_CableTable() {
    
    const [search, setSearch] = React.useState('')
    
    
    const columns: ColDef<IO_CableItem>[] = [
    { headerName: 'Inventory Serial', field: 'inventory_Serial', sortable: true },
    { headerName: 'Type', field: 'cable_type' , sortable: true},
    { headerName: 'Length', field: 'cable_length', sortable: true},
    { headerName: 'Version', field: 'cable_version' , sortable: true},
    { headerName: 'Description', field: 'cable_description' , sortable: false},
    { headerName: 'Location', field: 'inventory_location', sortable: false }
    ]

    const inventoryData: IO_CableItem[] = 
    [...Array(10)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        cable_type: "Ethernet " + index,
        cable_length: 5.5 + "ft",
        cable_version: "3.0",
        cable_description: "...",
        inventory_location: "Npb 2.260"
        }
    })
    
    function handleRowClicked(event: RowClickedEvent<IO_CableItem>) {
        if (event.data){
            console.log('Inventory Serial:', event.data?.inventory_Serial)
        }
        else{
            console.log('No Data Available for this row')
        }
    }

    const [filteredData, setFilteredData] = React.useState<IO_CableItem[]>(inventoryData)
    React.useEffect(()=>
        {
        const result = inventoryData.filter((inventoryItem)=>{
            return ( inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.cable_type.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.cable_length.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.cable_version.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase())
        )
        })
        setFilteredData(result)
        },[search])
    return (
    <>
        < div style={{width: '100%'}}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
            
            <div className="inventory" >IO_Cables</div>

            <input 
            className="search-bar"
            type="text"
            placeholder="Search"
            value={search}
            onChange={(searchEvent)=>(setSearch(searchEvent.target.value))}
            style={{ padding: '5px', width: '200px'}}
            />

            </div>
            <div className="ag-theme-alpine" style={{ height: 400, width: '100%' }}>IO Cables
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
