import React from 'react'
import { useParams, useSearchParams, useNavigate } from 'react-router-dom'
import { Book } from '../sampleItems'
import { Device } from '../sampleItems'
import { Equipment } from '../sampleItems'
import { IO_Cable } from '../sampleItems'

import { inventory } from '../sampleItems'

export type ItemType = Book | Device | Equipment | IO_Cable

export default function ItemDetail() {
    const navigate = useNavigate()
    const initialState: ItemType = {
        itemId: 0,
        inventory_Serial: 'ICF-1000',
        deviceId: 0,
        name: "Device 0",
        manufacturer: "YI",
        type: "Camera",
        features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
        model: "1080p Home Camera",
        modelYear: 2000,
        version: null,
        notes: null,
        addresses: null,
        networkProtocols: null
        }
    const parameters = useParams()
    const itemSerial = parameters.id
    const [searchParameters, setSearchParameters] = useSearchParams()
    const [item, setItem] = React.useState<ItemType>(initialState)
    let items: ItemType[]

    // check if admin
    // only display check-in button if admin
    
    // TODO show if item is available for checkout
        // TODO if not available, show who has it currently checked out
        // TODO if not unavailable, disable the checkout button
        // TODO if available, disable the check-in button
    // TODO handle users navigating to this page with an invalid inventorySerial

    React.useEffect(() => {
        // TODO fetch item type from API
        setItemType("book")

        // TODO fetch item details from API
        
        switch(searchParameters.get('type'))
        {
            case 'Book':
                items = inventory.Book
                break
            case 'Device':
                items = inventory.Device
                break
            case 'Equipment':
                items = inventory.Equipment
                break
            case 'Cable': 
                items = inventory.Cable
                break
            default:
                setItem({
                    itemId: 0,
                    inventory_Serial: 'ICF-1000',
                    deviceId: 0,
                    name: "Device 0",
                    manufacturer: "YI",
                    type: "Camera",
                    features: ["Camera", "Wi-Fi 2.4 GHz", "Motion Sensing"],
                    model: "1080p Home Camera",
                    modelYear: 2000,
                    version: null,
                    notes: null,
                    addresses: null,
                    networkProtocols: null
                    })
                break
        }
        if(items != null)
        {
        const foundItem = items.find(item => item.inventory_Serial === itemSerial)
        setItem(foundItem ? foundItem : initialState)
        }
    },[searchParameters])

    const ItemElements= ({ itemData }: {itemData: ItemType}) => {
        return (
            <ul>
                {Object.keys(itemData).map((key) => (
                    <li key={key}>
                        <h5>{key in itemData ? `${key}: ${itemData[key as keyof ItemType]}` : null}</h5>
                    </li>
                ))}
            </ul>
        )
    }

    return (
        <div style={{display: 'flex', flexWrap: 'wrap', alignItems: 'center'}}>
            <h1>IoT Inventory Item {itemSerial}</h1>
            <div style={{flexBasis: '100%', height: 0}}></div>
            <button onClick={()=> {navigate(-1)}}>Back</button>
            <div style={{flexBasis: '100%', height: 0}}></div>
            <img 
                src="https://www.nist.gov/sites/default/files/styles/960_x_960_limit/public/images/2020/05/29/shutterstock_520084003.jpg?itok=EKOx_Zrp" 
                alt="item" 
                style={{ alignContent: 'center', height: '40%', width: '40%'}}
            />
            <div style={{flexBasis: '100%', height: 0}}></div>
            <div>
                <ItemElements itemData={item} />
                {/* Checkout: Record who is checking out (authHook) and what is being checked out (invSerial) */}
                <button>Checkout</button>
            </div>
        </div>
    )
}
