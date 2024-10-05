import React from 'react'
import { useParams } from 'react-router-dom'

import PaginatedRecords from '../../components/PaginatedRecords'
import { Record } from '../../types'
import useAuthorization from '../../hooks/useAuthorization'
import { sampleAllRecords } from '../../sampleRecords'



export default function UserRecords() {

    const [records, setRecords] = React.useState<Record[]>(sampleAllRecords)
    const { authorization } = useAuthorization()
    const userId = Number(useParams().id)


    
    React.useEffect(() => {
        // TODO fetch user's records from API
    }, [])



    return (
        <div>
            {records && <PaginatedRecords data={records} rowsPerPage={10} />}
        </div>
    )
}
