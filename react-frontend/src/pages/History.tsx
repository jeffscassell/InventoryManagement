import React from 'react'

import PaginatedRecords from '../components/PaginatedRecords'
import { Record } from '../types'
import { sampleAllRecords } from "../sampleRecords"



export default function History() {

    const [records, setRecords] = React.useState<Record[]>(sampleAllRecords)



    // TODO fetch user's records from API
    React.useEffect(() => {
        // 
    }, [])



    // display history records in a table
    return (
        <PaginatedRecords data={records} rowsPerPage={2} />
    )
}
