import React from 'react'
import { useParams } from 'react-router-dom'
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import {
    AccessToken,
    InventoryItem,
    ItemTypes,
    Book,
    Device,
    Equipment,
    Cable
} from '../types'
import useAxiosPrivate from '../hooks/useAxiosPrivate'
import BookDisplay from '../components/BookDisplay'
import DeviceDisplay from '../components/DeviceDisplay'
import EquipmentDisplay from '../components/EquipmentDisplay'
import CableDisplay from '../components/CableDisplay'



interface Props {
    serial?: string
}

export default function ItemDetail(props: Props) {
    const { serial } = {
        serial: "",
        ...props
    }

    const parameters = useParams()
    let itemSerial = parameters?.serial
    if (!itemSerial)
        itemSerial = serial
    itemSerial = itemSerial.toUpperCase()

    const { authorization } = useAuthorization()
    const axiosPrivate = useAxiosPrivate()

    const token: AccessToken = jwtDecode(authorization.accessToken)
    const userIsAdmin = token.user.isAdmin
    const userIsFrozen = token.user.isFrozen

    const [item, setItem] = React.useState<InventoryItem>()
    const [feedback, setFeedback] = React.useState("")
    const [displayComponent, setDisplayComponent] = React.useState<JSX.Element>()


    React.useEffect(() => {
        if (itemSerial)
            fetchItem()
    }, [])


    React.useEffect(() => {
        if (item) {
            switch (item.itemType) {
                case ItemTypes.BOOK:
                    setDisplayComponent(<BookDisplay book={item as Book} />)
                    break
                case ItemTypes.DEVICE:
                    setDisplayComponent(<DeviceDisplay device={item as Device} />)
                    break
                case ItemTypes.EQUIPMENT:
                    setDisplayComponent(<EquipmentDisplay equipment={item as Equipment} />)
                    break
                case ItemTypes.CABLE:
                    setDisplayComponent(<CableDisplay cable={item as Cable} />)
                    break
            }
        }
    }, [item])


    async function fetchItem() {
        try {
            const response = await axiosPrivate.get(`/api/singleItem/${itemSerial?.toUpperCase()}`)
            setItem(response.data)
        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else
                setFeedback(error.response?.data?.message)
        }
    }


    async function handleCheckout(serial: string) {
        setFeedback("")

        try {
            await axiosPrivate.post(`/api/checkOut/${serial}`)
        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else
                setFeedback(error.response?.data?.message)
        }

        fetchItem()
    }


    async function handleCheckin(serial: string) {
        setFeedback("")

        try {
            await axiosPrivate.post(`/api/checkIn/${serial}`)
        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else
                setFeedback(error.response?.data?.message)
        }
        
        fetchItem()
    }


    return (
        <div id="item-detail">
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            {item
                ? <>
                    <img
                        src="https://www.nist.gov/sites/default/files/styles/960_x_960_limit/public/images/2020/05/29/shutterstock_520084003.jpg?itok=EKOx_Zrp"
                        alt="item"
                        style={{ width: '35%', display: "block", marginLeft: "auto", marginRight: "auto" }}
                    />
                    <br />
                    <br />

                    {displayComponent && displayComponent}
                    <br />

                    <div style={{ display: "flex", justifyContent: "center" }}>
                        <button
                            type="button" disabled={item.currentHolder !== null || userIsFrozen}
                            onMouseUp={() => handleCheckout(item.inventorySerial)}
                        >
                            Check Out
                        </button>
                        
                        {userIsAdmin && <>
                            <button
                                type="button" disabled={item.currentHolder === null}
                                onMouseUp={() => handleCheckin(item.inventorySerial)}
                            style={{ marginLeft: "15px" }}
                            >
                                Check In
                            </button>
                            <br />
                        </>}
                    </div>
                </>
                : "Item not found!"
            }
        </div>
    )
}
