import React from "react"
import { Link, useParams } from "react-router-dom"

import { Record } from "../types"
import { sampleAllRecords } from "../sampleRecords"
import { TimeUtilities as utils } from "../utils"



export default function RecordDetail() {

    const parameters = useParams()

    //! could non-number manual input cause a crash?
    const recordId = Number(parameters.id)  // found in URL -- /record/:id
    const [record, setRecord] = React.useState<Record>()



    async function getRecord() {
        // try {
        //     const response = await axios.get...
        // }
    }

    async function getItem() {
        // get("/api/item/icf-1000")
    }

    React.useEffect(() => {
        // fetch specified record from API
        getRecord()
        getItem()

        // TODO update after API development
        setRecord(sampleAllRecords.find(record => record.recordId === recordId))
    })



    return (
        <>
            Record ID: {record?.recordId}
            <br />
            Inventory serial number: <Link to={`/item/${record?.inventorySerial}?type=${record?.inventoryType}`}>{record?.inventorySerial}</Link>
            <br />
            Name: {record?.name}
            <br />
            Date checked out: {record?.dateCheckedOut && utils.getLongTimeStamp(record.dateCheckedOut)}
            <br />
            Date due: {record?.dateDue && utils.getLongTimeStamp(record.dateDue)}
            <br />
            Date checked in: {record?.dateCheckedIn && utils.getLongTimeStamp(record.dateCheckedIn)}
            <br />
        </>
    )
}