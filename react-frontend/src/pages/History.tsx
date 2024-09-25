import React from 'react'

import PaginatedRecords from '../components/PaginatedRecords'
import { Record } from '../types'
import { sampleAllRecords } from "../sampleRecords"



export default function History() {

    // TODO remove after API development
    const sampleRecords: Record[] = sampleAllRecords



    // TODO fetch history from API
    React.useEffect(() => {
        //
    }, [])



    // display history records in a table
    return (
        <PaginatedRecords data={sampleRecords} rowsPerPage={2} />
    )
}
