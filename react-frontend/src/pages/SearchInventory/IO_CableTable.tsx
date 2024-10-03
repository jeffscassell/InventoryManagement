import React from 'react'
import {  useNavigate } from "react-router-dom"
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'
import { cables } from '../../sampleItems'

export interface IO_CableCols {
    inventory_Serial: string,
    cable_type: string,
    cable_length: number,
    cable_version: string | null,
    cable_description: string | null,
    inventory_location: string
}

export default function IO_CableTable() {
    
    
    
    
    const navigate = useNavigate()
    const [isGrouped, setIsGrouped] = React.useState(true)
    const [search, setSearch] = React.useState('')
    const [columns, setColumns] = React.useState<ColDef[]>([
    { headerName: 'Inventory Serial', field: 'inventory_Serial', sortable: true },
    { headerName: 'Type', field: 'cable_type' , sortable: true},
    { headerName: 'Length', field: 'cable_length', sortable: true},
    { headerName: 'Version', field: 'cable_version' , sortable: true},
    { headerName: 'Description', field: 'cable_description' , sortable: false},
    { headerName: 'Location', field: 'inventory_location', sortable: false }
    ])

    const inventoryData: IO_CableCols[] = 
    cables.map( (cable) => {
        return {
        inventory_Serial: cable.inventory_Serial,
        cable_type: cable.name,
        cable_length: cable.length,
        cable_version: cable.version,
        cable_description: cable.description,
        inventory_location: "Npb 2.260"
        }
    })
    
    const groupData = inventoryData.filter((inventoryItem, index, arr) => {
        return arr.findIndex((curInventoryItem) => curInventoryItem.cable_type === inventoryItem.cable_type) === index
    })

    const [filteredData, setFilteredData] = React.useState<IO_CableCols[]>(groupData)
    

    function handleRowClicked(event: RowClickedEvent<IO_CableCols>) {
        if (event.data){
        
        console.log('Inventory Serial:', event.data?.inventory_Serial)
        if(isGrouped)
        {
            const result = inventoryData.filter(
            (inventoryItem) => inventoryItem.cable_type.toLowerCase() === (event?.data?.cable_type?.toLowerCase() ?? "")
            )
            setColumns((prevColumns) => prevColumns.map((columnRow)=> columnRow.field === 'inventory_Serial' ? { ...columnRow, hide: false} : columnRow))
            setFilteredData(result)
            setIsGrouped((prevIsGrouped) => (!prevIsGrouped))
        }
        else if(!isGrouped)
        {
            navigate(`/item/${event.data?.inventory_Serial}?type=Cable`)
        }
        }
        else{
        console.log('No Data Available for this row')
        }
    }

    function handleReturnOnClicked()
    {
        setFilteredData(groupData)
        setIsGrouped((prevIsGrouped) => (!prevIsGrouped))
    }


    React.useEffect(()=>
        {
        const result = (isGrouped? groupData: inventoryData).filter((inventoryItem)=>{
            return ( inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
            inventoryItem.cable_type.toLowerCase().match(search.toLowerCase()) ||
            (!isNaN(Number(search)) && inventoryItem.cable_length === Number(search)) ||
            (!inventoryItem.cable_version || inventoryItem.cable_version.toLowerCase().match(search.toLowerCase()) )||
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
            
            {!isGrouped && <button onClick={handleReturnOnClicked}>Return</button>}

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
