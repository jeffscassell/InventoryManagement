import React from 'react'
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'

interface BookItem {
    inventory_Serial: string,
    book_title: string,
    book_author: string,
    book_edition: string,
    book_publishYear: number,
    book_pageCount: number,
    book_isbn: string,
    inventory_location: string
}

export default function BookTable() {
    const [search, setSearch] = React.useState('')
    
    
    const columns: ColDef<BookItem>[] = [
    { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2 , sortable: true },
    { headerName: 'Book Title', field: 'book_title' , flex: 1 , sortable: true },
    { headerName: 'Book Author', field: 'book_author' , flex: 1 , sortable: true },
    { headerName: 'Book Edition', field: 'book_edition' , flex: 1 , sortable: false },
    { headerName: 'Publish Year', field: 'book_publishYear' , flex: 1 , sortable: true },
    { headerName: 'Page Count', field: 'book_pageCount' , flex: 1 , sortable: true },
    { headerName: 'ISBN', field: 'book_isbn' , flex: 1 , sortable: false },
    { headerName: 'Location', field: 'inventory_location', flex: 1 , sortable: false }
    ]

    const inventoryData: BookItem[] = 
    [...Array(10)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        book_title: "Book " + index,
        book_author: "Author" + index,
        book_edition: "Version" + index,
        book_publishYear: 2002 + index,
        book_pageCount: 165 + index,
        book_isbn: "ISBN" + index,
        inventory_location: "Npb 2.260"
        }
    })
    
    const [filteredData, setFilteredData] = React.useState<BookItem[]>(inventoryData)

    function handleRowClicked(event: RowClickedEvent<BookItem>) {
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
            return(
                inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.book_title.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.book_author.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.book_edition.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.book_publishYear.toString().match(search.toLowerCase()) ||
                inventoryItem.book_pageCount.toString().match(search.toLowerCase()) ||
                inventoryItem.book_isbn.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.inventory_location.toLowerCase().match(search.toLowerCase())
            ) 
        })
        setFilteredData(result)
        },[search])
    return (
    <>
    < div style={{width: '100%'}}>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
    <div className="inventory" >Books</div>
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
