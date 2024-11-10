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
import DeviceDisplay from '../components/deviceDisplay'
import EquipmentDisplay from '../components/EquipmentDisplay'
import CableDisplay from '../components/CableDisplay'


export default function ItemDetail() {

    const parameters = useParams()
    const itemSerial = parameters.serial
    const { authorization } = useAuthorization()
    const axiosPrivate = useAxiosPrivate()

    const token: AccessToken = jwtDecode(authorization.accessToken)
    const userIsAdmin = token.user.isAdmin

    const [item, setItem] = React.useState<InventoryItem>()
    const [itemType, setItemType] = React.useState("")
    const [feedback, setFeedback] = React.useState("")
    const [component, setComponent] = React.useState<JSX.Element>()


    React.useEffect(() => {
        fetchItem()
    }, [])


    React.useEffect(() => {
        if (itemType && item) {
            switch (itemType) {
                case ItemTypes.BOOK:
                    setComponent(<BookDisplay book={item as Book} />)
                    break
                case ItemTypes.DEVICE:
                    setComponent(<DeviceDisplay device={item as Device} />)
                    break
                case ItemTypes.EQUIPMENT:
                    setComponent(<EquipmentDisplay equipment={item as Equipment} />)
                    break
                case ItemTypes.CABLE:
                    setComponent(<CableDisplay cable={item as Cable} />)
                    break
            }
        }
    }, [itemType])


    async function fetchItem() {
        try {
            const response = await axiosPrivate.get(`/singleItem/${itemSerial}`)
            setItemType(response.data.itemType)
            setItem(response.data.item)
        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else
                setFeedback(error.response?.data?.message)
        }
    }


    async function handleCheckout(serial: string) {
        try {
            await axiosPrivate.post(`/checkOut/${serial}`)
        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else
                setFeedback(error.response?.data?.message)
        }
    }


    async function handleCheckin(serial: string) {
        try {
            await axiosPrivate.post(`/checkIn/${serial}`)
        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else
                setFeedback(error.response?.data?.message)
        }
    }


    return (
        <div style={{ flexWrap: 'wrap', alignItems: 'center' }}>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            <img
                src="https://www.nist.gov/sites/default/files/styles/960_x_960_limit/public/images/2020/05/29/shutterstock_520084003.jpg?itok=EKOx_Zrp"
                alt="item"
                style={{ alignContent: 'center', height: '40%', width: '40%' }}
            />
            <br />
            <br />

            {component && component}
            <br />
            <br />

            {item && <>
                <button type="button" disabled={item.currentHolder !== null} onMouseUp={() => handleCheckout(item.inventorySerial)}>Check Out</button>
                
                {userIsAdmin && <>
                    <button type="button" disabled={item.currentHolder === null} onMouseUp={() => handleCheckin(item.inventorySerial)}>Check In</button>
                    <br />
                </>}
            </>}

        </div>
    )
}
