import React from 'react'
import { useNavigate } from 'react-router-dom'

import Text from '../../components/inputs/Text'



export default function CheckInInventory() {

    // todo convert to a layout so that it's easier to checkin lots of inventory without having to
        // back navigate constantly

    const [serial, setSerial] = React.useState("")
    const navigate = useNavigate()


    function handleSubmit(event: React.FormEvent) {
        event.preventDefault()

        navigate(`/item/${serial}`)
    }


    return (
        <div>
            <form onSubmit={handleSubmit}>
                <Text
                    id="inventorySerial" label="Inventory Serial" value={serial} autoComplete="off" required={true}
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setSerial(e.target.value)}
                />
                <button>Submit</button>
            </form>
        </div>
    )
}
