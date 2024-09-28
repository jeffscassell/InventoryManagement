import React from 'react'
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'

interface DeviceItem {
    inventory_Serial: string,
    device_name: string,
    device_model: string,
    device_modelYear: number,
    device_version: string,
    device_manufacturer: string,
    device_type: string,
    inventory_location: string
}

export default function DeviceTable() {
    
    const [search, setSearch] = React.useState('')
    const columns: ColDef<DeviceItem>[] = [
        { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2, sortable: true },
        { headerName: 'Device Name', field: 'device_name' , flex: 1, sortable: true},
        { headerName: 'Model', field: 'device_model' , flex: 1, sortable: false},
        { headerName: 'Year', field: 'device_modelYear' , flex: 1, sortable: true},
        { headerName: 'Version', field: 'device_version' , flex: 1, sortable: false},
        { headerName: 'Manufacturer', field: 'device_manufacturer' , flex: 1, sortable: true},
        { headerName: 'Type', field: 'device_type' , flex: 1, sortable: true},
        { headerName: 'Location', field: 'inventory_location', flex: 1, sortable: false }
    ]
    const inventoryData: DeviceItem[] = 
    [...Array(10)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        device_name: "Device " + index,
        device_model: "xxxxxx",
        device_modelYear: 2000 + index,
        device_version: "X.x",
        device_manufacturer: "Yi Home",
        device_type: "Camera",
        inventory_location: "Npb 2.260"
        }
    })
    
    const [filteredData, setFilteredData] = React.useState<DeviceItem[]>(inventoryData)

    function handleRowClicked(event: RowClickedEvent<DeviceItem>) {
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
                inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.device_name.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.device_model.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.device_modelYear.toString().match(search.toLowerCase()) ||
                inventoryItem.device_version.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.device_manufacturer.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.device_type.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase())
            )
        })
        setFilteredData(result)
        },[search])
    return (
    <>
    < div style={{width: '100%'}}>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
        <div className="inventory" >Devices</div>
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
            pagination={true}
            onRowClicked={handleRowClicked}
            />
        </div>
    </div>
    </>
    )
}
