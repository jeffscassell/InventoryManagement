import React from "react"
import { NavLink, useParams } from "react-router-dom"

import { Record } from "../types"
import { TimeUtilities as utils } from "../utils"
import useAxiosPrivate from "../hooks/useAxiosPrivate"



export default function RecordDetail() {

    const parameters = useParams()
    const axiosPrivate = useAxiosPrivate()

    //! could non-number manual input cause a crash?
    const recordId = Number(parameters.id)  // found in URL -- /record/:id
    const [record, setRecord] = React.useState<Record>()
    const [feedback, setFeedback] = React.useState("")


    async function getRecord() {
        try {
            const response = await axiosPrivate.get(`/api/records/${recordId}`)
            const fetchedRecord = response.data
            setRecord(fetchedRecord)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
            }
        }
    }


    React.useEffect(() => {
        getRecord()
    }, [])


    return (
        <div id="record-detail">
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            <strong>Record ID:</strong> {record?.id}
            <br />
            <strong>Inventory serial number:</strong> <NavLink to={`/item/${record?.inventorySerial}?type=${record?.itemType}`}>{record?.inventorySerial}</NavLink>
            <br />
            <strong>Name:</strong> {record?.name}
            <br />
            <strong>Date checked out:</strong> {record?.dateCheckedOut && utils.convertToLocal(record.dateCheckedOut)}
            <br />
            <strong>Date due:</strong> {record?.dateDue && utils.convertToLocal(record.dateDue)}
            <br />
            <strong>Date checked in:</strong> {record?.dateCheckedIn ? utils.convertToLocal(record.dateCheckedIn) : "Still Open"}
            <br />
            <strong>Days remaining:</strong> {record?.daysRemaining && record.daysRemaining}
        </div>
    )
}