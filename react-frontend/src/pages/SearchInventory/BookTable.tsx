import React from 'react'
import DataTable, { TableColumn } from 'react-data-table-component'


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
    const [filterData, setFilterData] = React.useState(
    {
        number: 10,
        search: "",
    }
    )

    
    
    const columns: TableColumn<BookItem>[] = [
    { name: 'Inventory Serial', selector: (row: BookItem) => row.inventory_Serial, sortable: true },
    { name: 'Book Title', selector: (row: BookItem) => row.book_title , sortable: true },
    { name: 'Book Author', selector: (row: BookItem) => row.book_author , sortable: true },
    { name: 'Book Edition', selector: (row: BookItem) => row.book_edition , sortable: false },
    { name: 'Publish Year', selector: (row: BookItem) => row.book_publishYear , sortable: true },
    { name: 'Page Count', selector: (row: BookItem) => row.book_pageCount , sortable: true },
    { name: 'ISBN', selector: (row: BookItem) => row.book_isbn , sortable: false },
    { name: 'Location', selector: (row: BookItem) => row.inventory_location, sortable: false }
    ]

    const inventoryData: BookItem[] = 
    [...Array(filterData.number)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        book_title: "Book" + index,
        book_author: "Author" + index,
        book_edition: "Version" + index,
        book_publishYear: 2002 + index,
        book_pageCount: 165 + index,
        book_isbn: "ISBN" + index,
        inventory_location: "Npb 2.260"
        }
    })

    return (
    <>
    <div className="book-table">Books</div>
        <DataTable 
        columns={columns}
        data={inventoryData}
        />
    </>
    )
}
