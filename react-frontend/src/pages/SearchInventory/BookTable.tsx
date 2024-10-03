import React from 'react'
import {  useNavigate } from "react-router-dom"
import {AgGridReact} from 'ag-grid-react'
import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import { ColDef, RowClickedEvent } from 'ag-grid-community'
import { books } from '../../sampleItems'

export interface BookCols {
    inventory_Serial: string,
    book_title: string,
    book_author: string | string[],
    book_edition: string | null,
    book_publishYear: number | null,
    book_pageCount: number | null,
    book_isbn: string,
    inventory_location: string
}

export default function BookTable() {
    
    const navigate = useNavigate()

    const [isGrouped, setIsGrouped] = React.useState(true)
    const [search, setSearch] = React.useState('')
    const [columns, setColumns] = React.useState<ColDef[]>([
    { headerName: 'Inventory Serial', field: 'inventory_Serial', flex: 2 , sortable: true },
    { headerName: 'Book Title', field: 'book_title' , flex: 1 , sortable: true },
    { headerName: 'Book Author', field: 'book_author' , flex: 1 , sortable: true },
    { headerName: 'Book Edition', field: 'book_edition' , flex: 1 , sortable: false },
    { headerName: 'Publish Year', field: 'book_publishYear' , flex: 1 , sortable: true },
    { headerName: 'Page Count', field: 'book_pageCount' , flex: 1 , sortable: true },
    { headerName: 'ISBN', field: 'book_isbn' , flex: 1 , sortable: false },
    { headerName: 'Location', field: 'inventory_location', flex: 1 , sortable: false }
    ])

    const inventoryData: BookCols[] = 
    books.map( (book) => {
        return {
        inventory_Serial: book.inventory_Serial,
        book_title: book.name,
        book_author: book.author,
        book_edition: book.edition,
        book_publishYear: book.year,
        book_pageCount: book.pageCount,
        book_isbn: book.isbn,
        inventory_location: "Npb 2.260"
        }
    })
    const groupData = inventoryData.filter((inventoryItem, index, arr) => {
        return arr.findIndex((curInventoryItem) => curInventoryItem.book_title === inventoryItem.book_title) === index
    })
    const [filteredData, setFilteredData] = React.useState<BookCols[]>(groupData)

    function handleRowClicked(event: RowClickedEvent<BookCols>) {
        if (event.data){
        
        console.log('Inventory Serial:', event.data?.inventory_Serial)
        if(isGrouped)
        {
            const result = inventoryData.filter(
            (inventoryItem) => inventoryItem.book_title.toLowerCase() === (event?.data?.book_title?.toLowerCase() ?? "")
            )
            setColumns((prevColumns) => prevColumns.map((columnRow)=> columnRow.field === 'inventory_Serial' ? { ...columnRow, hide: false} : columnRow))
            setFilteredData(result)
            setIsGrouped((prevIsGrouped) => (!prevIsGrouped))
        }
        else if(!isGrouped)
        {
            navigate(`/item/${event.data?.inventory_Serial}?type=Book`)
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
            return(
                inventoryItem.inventory_Serial.toLowerCase().match(search.toLowerCase()) ||
                inventoryItem.book_title.toLowerCase().match(search.toLowerCase()) ||
                (Array.isArray(inventoryItem.book_author) ? 
                inventoryItem.book_author.some(bookAuthor => bookAuthor.toLowerCase().match(search.toLowerCase())):
                inventoryItem.book_author.toLowerCase().match(search.toLowerCase())) ||
                (!inventoryItem.book_edition || inventoryItem.book_edition.toLowerCase().match(search.toLowerCase())) ||
                (!inventoryItem.book_publishYear || inventoryItem.book_publishYear.toString().match(search.toLowerCase())) ||
                (!inventoryItem.book_pageCount || inventoryItem.book_pageCount.toString().match(search.toLowerCase())) ||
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
        pagination={true}
        onRowClicked={handleRowClicked}
        />
    </div>
    </div>
    </>
    )
}
