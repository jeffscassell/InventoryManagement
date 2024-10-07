import React from 'react'
import { useParams } from 'react-router-dom'

import useAuthorization from '../hooks/useAuthorization'
import { books } from '../sampleItems'



export default function ItemDetail() {

    const parameters = useParams()
    const inventorySerial = parameters.serial
    const { authorization } = useAuthorization()
    // TODO update after API development
    const [item, setItem] = React.useState(books[1])
    
    // check if admin
    // only display check-in button if admin
    
    // TODO show if item is available for checkout
    // TODO if not available, show who has it currently checked out
    // TODO if not unavailable, disable the checkout button
    // TODO if available, disable the check-in button
    // TODO handle users navigating to this page with an invalid inventorySerial
    


    React.useEffect(() => {
        // TODO fetch item details from API
    })



    return (
        <div>
            Item Details of inventory serial: <strong>{inventorySerial}</strong>
            <br />
            ...
            <br />
            <br />

            {}
        </div>
    )
}
