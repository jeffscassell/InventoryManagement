import React, { useMemo } from 'react'
import {  useNavigate, useSearchParams } from "react-router-dom"
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'
import { inventory } from '../../sampleItems'
import { ItemType } from '../ItemDetail'
import { InventoryCols } from '../../types'


export default function Inventory() {
  
  const navigate = useNavigate()
  
  const [searchParameters, setSearchParameters] = useSearchParams()
  //const currentPage = Number(searchParameters.get("page")) || 1
  const currentGroup = searchParameters.get("group") || ""
  const search = searchParameters.get("search") || ""

  const columns: ColDef[] = useMemo(()=> [
    { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2, hide: !currentGroup },
    { headerName: 'Item Name', field: 'inventory_displayName', flex: 1, sortable: true },
    { headerName: 'Inventory Type', field: 'inventory_type_displayName', flex: 1, sortable: true },
    { headerName: 'Location', field: 'inventory_location', flex: 1, sortable: false },
    {headerName: 'Quantity', field: 'quantity', hide: !(!currentGroup), flex: 1}
  ], [currentGroup])

  const inventoryData: InventoryCols[] = useMemo(()=>{
    return Object.entries(inventory).flatMap(([type, inventoryItems]) => {
    return inventoryItems.map((curInventoryItem: ItemType) => {
      let displayName = ""
      if('deviceId' in curInventoryItem || 'equipmentId' in curInventoryItem)
          displayName = curInventoryItem?.name
      if('bookId' in curInventoryItem)        
          displayName = curInventoryItem?.title
      if('cableId' in curInventoryItem)
          displayName = curInventoryItem?.type
      return {
      inventory_Serial: curInventoryItem.inventorySerial,
      inventory_displayName: displayName,
      inventory_type_displayName: type,
      inventory_location: "Npb 2.260",
      quantity: 1
      }
    })
  })}, [inventory])
    
    
    const groupData = useMemo(()=>{
      return inventoryData.filter((inventoryItem, index, arr) => {
        return arr.findIndex((curInventoryItem) => curInventoryItem.inventory_displayName === (inventoryItem.inventory_displayName)) === index})  
    }, [inventoryData]) 
    const [filteredData, setFilteredData] = React.useState<InventoryCols[]>(currentGroup? inventoryData.filter(
      (inventoryItem) => inventoryItem.inventory_displayName.toLowerCase() === (currentGroup.toLowerCase())
    ): groupData)

  function handleRowClicked(event: RowClickedEvent<InventoryCols>) {
    if (event.data){
      
      console.log('Inventory Serial:', event.data?.inventory_Serial)
      if(!searchParameters.get('group'))
      {
        setSearchParameters( oldParams => {
          return {...oldParams,
              group: event.data?.inventory_displayName
          }
        })
      }
      else if(searchParameters.get('group'))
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
      setSearchParameters( oldParams => {
        return {...oldParams,
            group: ""
        }
      })
      setFilteredData(groupData)
    }
  
  

  React.useEffect(()=>
  {
    const group = searchParameters.get('group')
    const result = (group ? inventoryData: groupData).filter((inventoryItem)=>{
      const matchGroup = group? inventoryItem.inventory_displayName.toLowerCase() === group.toLowerCase() : true
      const matchSearch =  
        inventoryItem.inventory_displayName.toLowerCase().match(search.toLowerCase()) ||
        inventoryItem.inventory_type_displayName.toLowerCase().match(search.toLowerCase()) ||
        inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
        inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase())
      
      return matchGroup && matchSearch
    })
    setFilteredData(result)
  }, [searchParameters, search]);



  return (
    < div style={{width: '100%'}}>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
      <div className="inventory" >Inventory Items</div>
      {searchParameters.get('group') && <button onClick={handleReturnOnClicked}>Return</button>}
      <input 
      className="search-bar"
      type="text"
      placeholder="Search"
      value={search}
      onChange={(searchEvent)=>(setSearchParameters( oldParams => {
        return {...oldParams,
            search: searchEvent.target.value,
            group: searchParameters.get('group')
        }
      }))}
      style={{ padding: '5px', width: '200px'}}
      />
      </div>
      <div className="ag-theme-alpine" style={{ height: 400, width: '100%' }}>
      <AgGridReact
        pagination={true}
        paginationPageSize={10}
        paginationPageSizeSelector={[10,15,20,50,100]}
        columnDefs={columns}
        rowData={filteredData}
        onRowClicked={handleRowClicked}
      />
      </div>
    </div>
  )
}
