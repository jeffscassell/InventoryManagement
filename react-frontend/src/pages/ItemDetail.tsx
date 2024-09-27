import React from 'react'
import { useParams } from 'react-router-dom'



export default function ItemDetail() {

    const parameters = useParams()
    const itemId = Number(parameters.id)
    


    React.useEffect(() => {
        // TODO fetch item details from API
    })



    return (
        <div>
            ItemDetail
        </div>
    )
}
