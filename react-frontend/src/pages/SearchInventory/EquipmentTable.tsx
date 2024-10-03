import React from 'react'
import {  useNavigate } from "react-router-dom"
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'
import { equipment } from '../../sampleItems'


export interface EquipmentCols {
    inventory_Serial: string,
    equipment_name: string,
    equipment_description: string | null,
    equipment_type: string,
    equipment_manufacturer: string,
    inventory_location: string
}

export default function EquipmentTable() {

    const navigate = useNavigate()

    const [isGrouped, setIsGrouped] = React.useState(true)
    const [search, setSearch] = React.useState('')
    const [columns, setColumns] = React.useState<ColDef[]>([
    { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2 , sortable: true },
    { headerName: 'Equipment Name', field: 'equipment_name', flex: 1 , sortable: true},
    { headerName: 'Description', field: 'equipment_description' , flex: 1  , sortable: false },
    { headerName: 'Type', field: 'equipment_type' , flex: 1 , sortable: true},
    { headerName: 'Manufacturer', field: 'equipment_manufacturer' , flex: 1 , sortable: false},
    { headerName: 'Location', field: 'inventory_location', flex: 1 , sortable: false }
    ])

    const inventoryData: EquipmentCols[] = 
    equipment.map( (curEquipment) => {
        return {
        inventory_Serial: curEquipment.inventory_Serial,
        equipment_name: curEquipment.name,
        equipment_description: curEquipment.description,
        equipment_type: curEquipment.type,
        equipment_manufacturer: curEquipment.manufacturer,
        inventory_location: "Npb 2.260"
        }
    })
    const groupData = inventoryData.filter((inventoryItem, index, arr) => {
        return arr.findIndex((curInventoryItem) => curInventoryItem.equipment_name === inventoryItem.equipment_name) === index
    })
    const [filteredData, setFilteredData] = React.useState<EquipmentCols[]>(groupData)

    function handleRowClicked(event: RowClickedEvent<EquipmentCols>) {
        if (event.data){
        
        console.log('Inventory Serial:', event.data?.inventory_Serial)
        if(isGrouped)
        {
            const result = inventoryData.filter(
            (inventoryItem) => inventoryItem.equipment_name.toLowerCase() === (event?.data?.equipment_name?.toLowerCase() ?? "")
            )
            setColumns((prevColumns) => prevColumns.map((columnRow)=> columnRow.field === 'inventory_Serial' ? { ...columnRow, hide: false} : columnRow))
            setFilteredData(result)
            setIsGrouped((prevIsGrouped) => (!prevIsGrouped))
        }
        else if(!isGrouped)
        {
            navigate(`/item/${event.data?.inventory_Serial}?type=Equipment`)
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
