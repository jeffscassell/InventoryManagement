import React from 'react'
import {  useNavigate } from "react-router-dom"
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'
import { inventory } from '../../sampleItems'
import { ItemType } from '../ItemDetail'
export interface InventoryCols {
    inventory_Serial: string,
    inventory_displayName: string,
    inventory_type_displayName: string,
    inventory_location: string,
    quantity: number
}


export default function Inventory() {
  
  const navigate = useNavigate()
  const [isGrouped, setIsGrouped] = React.useState(true)
  const [search, setSearch] = React.useState('')
  const [columns, setColumns] = React.useState<ColDef[]>([
    { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2, hide: true },
    { headerName: 'Item Name', field: 'inventory_displayName', flex: 1, sortable: true },
    { headerName: 'Inventory Type', field: 'inventory_type_displayName', flex: 1, sortable: true },
    { headerName: 'Location', field: 'inventory_location', flex: 1, sortable: false },
    {headerName: 'Quantity', field: 'quantity', aggFunc: "sum", flex: 1}
  ])

  const inventoryData: InventoryCols[] = 
    Object.entries(inventory).flatMap(([type, inventoryItems]) => {
      return inventoryItems.map((curInventoryItem: ItemType) => {
        return {
        inventory_Serial: curInventoryItem.inventory_Serial,
        inventory_displayName: curInventoryItem.name,
        inventory_type_displayName: type,
        inventory_location: "Npb 2.260",
        quantity: 1
        }
      })
    })
    
    const groupData = inventoryData.filter((inventoryItem, index, arr) => {
      return arr.findIndex((curInventoryItem) => curInventoryItem.inventory_displayName === inventoryItem.inventory_displayName) === index
    })

    const [filteredData, setFilteredData] = React.useState<InventoryCols[]>(groupData)

  function handleRowClicked(event: RowClickedEvent<InventoryCols>) {
    if (event.data){
      
      console.log('Inventory Serial:', event.data?.inventory_Serial)
      if(isGrouped)
      {
        const result = inventoryData.filter(
          (inventoryItem) => inventoryItem.inventory_displayName.toLowerCase() === (event?.data?.inventory_displayName?.toLowerCase() ?? "")
        )
        setColumns((prevColumns) => prevColumns.map((columnRow)=> columnRow.field === 'inventory_Serial' ? { ...columnRow, hide: false} : columnRow))
        setFilteredData(result)
        setIsGrouped((prevIsGrouped) => (!prevIsGrouped))
      }
      else if(!isGrouped)
      {
        navigate(`/item/${event.data?.inventory_Serial}?type=${event.data?.inventory_type_displayName}`)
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
        inventoryItem.inventory_displayName.toLowerCase().match(search.toLowerCase()) ||
        inventoryItem.inventory_type_displayName.toLowerCase().match(search.toLowerCase()) ||
        inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
        inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase())
      )
    })
    setFilteredData(result)
  },[search])



  return (
    < div style={{width: '100%'}}>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
      <div className="inventory" >Inventory Items</div>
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
