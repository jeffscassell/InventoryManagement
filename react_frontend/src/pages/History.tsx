import React from 'react'

import PaginatedRecords from '../components/PaginatedRecords'
import { Record } from '../types'
import useAxiosPrivate from '../hooks/useAxiosPrivate'


export default function History() {

    const [records, setRecords] = React.useState<Record[]>([])
    const axiosPrivate = useAxiosPrivate()


    React.useEffect(() => {
        getAllRecords()
    }, [])


    async function getAllRecords() {
        try {
            const response = await axiosPrivate.get("/records/all")
            const records = response.data
            setRecords(records)
        } catch (error) {
            console.error(error)
        }
    }



    // display history records in a table
    return (
        <PaginatedRecords data={records} rowsPerPage={2} />
    )
}
