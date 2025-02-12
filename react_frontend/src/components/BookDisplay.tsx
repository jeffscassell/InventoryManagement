import { Book } from '../types'
import { MiscUtilities as utils } from '../utils'


interface Props {
    book: Book
}

export default function BookDisplay(props: Props) {

    // todo add current storage location

    const authors = utils.makeStringFromArray(props.book.authors)

    return (
        <div>
            <strong>Title:</strong> {props.book.title}
            <br />
            <strong>Author(s):</strong> {authors}
            <br />
            
            {props.book.isbn ? <>
                    <strong>ISBN:</strong> {props.book.isbn}
                    <br />
                </> : <>
                    <strong>Local Book Number:</strong> {props.book.localBookNumber}
                    <br />
                </>
            }
            
            {props.book.edition && <>
                <strong>Edition:</strong> {props.book.edition}
                <br />
            </>}
            
            {props.book.year && <>
                <strong>Publish Year:</strong> {props.book.year}
                <br />
            </>}
            
            {props.book.pageCount && <>
                <strong>Page Count:</strong> {props.book.pageCount}
                <br />
            </>}
            
            <br />
            <strong>Inventory Serial:</strong> {props.book.inventorySerial}
            <br />
            <strong>Current Holder:</strong> {props.book.currentHolder ? props.book.currentHolder : "Available for checkout"}
            <br />
            <br />
        </div>
    )
}
