import React from 'react'

import PaginatedRecords from '../components/PaginatedRecords'
import { sampleOpenRecords } from '../sampleRecords'
import { Record } from '../types'
import useAxiosPrivate from '../hooks/useAxiosPrivate'



export default function Home() {

    const [records, setRecords] = React.useState<Record[]>([])
    const axiosPrivate = useAxiosPrivate()


    React.useEffect(() => {
        getRecords()
    }, [])


    async function getRecords() {
        try {
            const response = await axiosPrivate.get("/records")
            const records = response.data
            setRecords(records)
        } catch (error) {
            console.error(error)
        }

        // TODO replace after API development
        // setRecords(sampleOpenRecords)
    }


    return (
        <PaginatedRecords data={records} rowsPerPage={2} hideCheckedIn={true} />
    )
}
